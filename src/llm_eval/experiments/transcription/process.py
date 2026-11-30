"""Bounded local subprocess calls with no shell and no retained stderr bodies."""
from __future__ import annotations

import os
import signal
import subprocess
import tempfile
import threading
import time

from llm_eval.telemetry import psutil


class AdapterTimeout(TimeoutError):
    pass


class AdapterFailed(RuntimeError):
    pass


class AdapterOutputLimit(ValueError):
    pass


def stop(process, children=(), own_group=True):
    """Terminate the owned group and observed descendants; detached children are unsupported."""
    if os.name == 'nt':
        if process.poll() is None:
            subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=5, check=False)
    elif own_group:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if process.poll() is None:
        process.kill()
    # A child can create a new process group, and on Windows the original PID
    # may already have exited. Saved psutil handles guard against PID reuse.
    for child in children:
        try:
            child.kill()
        except psutil.Error:
            pass
    process.wait(timeout=5)


def run(argv, input_bytes=b'', timeout_s=60, cwd=None, env=None, on_started=None, max_stdout=1024 * 1024, new_session=True):
    """Return bounded stdout. stderr is drained and bounded but never exported.

    Temporary stdin avoids pipe write deadlocks when a wrapper does not read its
    request. Reader threads retain at most the configured limits, including when
    a child floods output before the next deadline poll.
    """
    if len(input_bytes) > 64 * 1024:
        raise ValueError('Adapter request exceeds size limit')
    if timeout_s <= 0:
        raise AdapterTimeout('Transcription request deadline expired')
    if psutil is None:
        raise RuntimeError('Install the telemetry extra for bounded subprocess tree cleanup')
    deadline = time.monotonic() + timeout_s
    overflow = threading.Event()
    captured = []

    def drain(pipe, maximum, keep):
        size = 0
        try:
            while True:
                chunk = pipe.read(8192)
                if not chunk:
                    return
                size += len(chunk)
                if size > maximum:
                    overflow.set()
                    return
                if keep:
                    captured.append(chunk)
        finally:
            pipe.close()

    with tempfile.TemporaryFile() as request:
        request.write(input_bytes); request.seek(0)
        process = subprocess.Popen(argv, stdin=request, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   shell=False, cwd=cwd, env=env, start_new_session=os.name != 'nt' and new_session,
                                   creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == 'nt' and new_session else 0)
        children = {}
        try:
            parent = psutil.Process(process.pid)
        except psutil.NoSuchProcess:
            parent = None

        def remember_children():
            # Keep descendants observed while the wrapper is alive; discovery
            # only after wait/poll loses children when the wrapper exits first.
            candidates = [parent] if parent is not None and parent.is_running() else list(children.values())
            for candidate in candidates:
                try:
                    for child in candidate.children(recursive=True):
                        children[(child.pid, child.create_time())] = child
                except psutil.Error:
                    pass
        if on_started:
            on_started(process.pid)
        readers = [threading.Thread(target=drain, args=(process.stdout, max_stdout, True), daemon=True),
                   threading.Thread(target=drain, args=(process.stderr, 64 * 1024, False), daemon=True)]
        for reader in readers:
            reader.start()
        try:
            while process.poll() is None:
                remember_children()
                if overflow.is_set():
                    raise AdapterOutputLimit('Adapter exceeded output limit')
                if time.monotonic() >= deadline:
                    raise AdapterTimeout('Transcription request deadline expired')
                overflow.wait(min(.02, max(.001, deadline - time.monotonic())))
            remember_children()
            stop(process, children=list(children.values()), own_group=new_session)
            for reader in readers:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise AdapterTimeout('Transcription request deadline expired during output drain')
                reader.join(timeout=remaining)
            if overflow.is_set():
                raise AdapterOutputLimit('Adapter exceeded output limit')
            if any(reader.is_alive() for reader in readers):
                raise AdapterTimeout('Transcription request deadline expired during output drain')
            if process.returncode:
                raise AdapterFailed('Adapter exited unsuccessfully; stderr omitted')
            result = b''.join(captured)
        finally:
            remember_children()
            stop(process, children=list(children.values()), own_group=new_session)
            for reader in readers:
                reader.join(timeout=max(0, min(1, deadline - time.monotonic())))
        # Successful completion includes draining and cleanup, not just parent exit.
        if time.monotonic() >= deadline:
            raise AdapterTimeout('Transcription request deadline expired during cleanup')
        return result
