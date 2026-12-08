"""Run the hidden tests of one generated module inside the grading container. Prints a start line, then one JSON line.

Usage: python -s -P run_tests.py SOLUTION.py TESTS.json ENTRY_POINT PER_CALL_TIMEOUT_S

The harness never imports this file: it is the container's entry point. It writes no files, opens no sockets and
reports no program output, only counts and failure kinds, so a generated program cannot smuggle text into a report.
The start line is written before the program is loaded: output that has it but no result line shows the harness that
the program, not the lane, ended the script."""
import builtins
import gc
import json
import math
import os
import re
import signal
import sys

MEMORY_LIMIT = 768 * 2 ** 20      # below the container's limit: a program that fills memory gets a MemoryError, not a kill
RESERVE = 16 * 2 ** 20            # held back, and given up when a call fails, so that the failure can be recorded in full memory
STARTED = '{"started": true}'
NAME = re.compile(r'[A-Za-z_][A-Za-z0-9_]{0,63}')
ARMED = [False]                   # whether the timer may interrupt: only while code of the program runs


class CallTimeout(BaseException):
    """Raised by the timer. Not an Exception, so that `except Exception` in a program does not swallow it."""


class Discard:
    """A stream that drops what a program prints."""

    def write(self, text):
        return len(text)

    def flush(self):
        pass


def _alarm(signum, frame):
    if ARMED[0]:
        raise CallTimeout()


def limited(seconds, function, *args):
    """Call `function` under a time limit. The timer fires again every second until the call ends, so a program that
    swallows one timeout is interrupted again. Outside the call it interrupts nothing."""
    signal.setitimer(signal.ITIMER_REAL, seconds, 1)
    ARMED[0] = True
    try:
        return function(*args)
    finally:
        ARMED[0] = False
        signal.setitimer(signal.ITIMER_REAL, 0)


def name_of(exc):
    """The class name of an exception when it is a plain identifier. A program can give a class any name."""
    try:
        name = type(exc).__name__
        return name if NAME.fullmatch(name) else 'other'
    except Exception:
        return 'other'


def same(actual, expected):
    if isinstance(expected, float) or isinstance(actual, float):
        return (isinstance(actual, (int, float)) and not isinstance(actual, bool) and isinstance(expected, (int, float))
                and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9))
    if isinstance(expected, list):
        return isinstance(actual, (list, tuple)) and len(actual) == len(expected) and all(same(a, e) for a, e in zip(actual, expected))
    if isinstance(expected, dict):
        return isinstance(actual, dict) and actual.keys() == expected.keys() and all(same(actual[k], expected[k]) for k in expected)
    return type(actual) is type(expected) and actual == expected


def load(source, namespace, entry_point):
    exec(compile(source, 'solution.py', 'exec'), namespace)
    function = namespace.get(entry_point)
    if not callable(function):
        raise NameError(entry_point + ' is not defined')
    return function


def check(function, call):
    """One call of the program and the comparison of what it returned, which can be an object of the program.
    Returns the failure kind, or None when the call passed."""
    actual = function(*call['args'], **call.get('kwargs', {}))
    if 'raises' in call:
        return 'no_exception'
    return None if same(actual, call['expected']) else 'wrong_result'


def main():
    solution, tests, entry_point, timeout = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))
    except (ImportError, ValueError, OSError):
        pass
    with open(tests, encoding='utf-8') as handle:
        calls = json.load(handle)['calls']
    with open(solution, encoding='utf-8', newline='') as handle:
        source = handle.read()
    # The built-in class of every expected exception, looked up before the program can replace it. A call that
    # expects ValueError passes with any subclass of it, as `except ValueError` would catch it.
    expected = {call['raises']: getattr(builtins, call['raises'], None) for call in calls if 'raises' in call}
    result = {'total': len(calls), 'passed': 0, 'failures': [], 'load_error': None}
    real_stdout = sys.stdout
    real_stdout.write(STARTED + '\n')
    real_stdout.flush()
    sys.stdout = sys.stderr = Discard()
    signal.signal(signal.SIGALRM, _alarm)
    namespace = {'__name__': 'solution'}
    reserve = [bytearray(RESERVE)]
    function = None
    try:
        function = limited(timeout, load, source, namespace, entry_point)
    except BaseException as exc:
        ARMED[0] = False
        reserve.clear()
        result['load_error'] = name_of(exc)
        calls = []
    for index, call in enumerate(calls):
        if function is None:      # the program kept memory full after an earlier call: it is not called again
            result['failures'].append({'index': index, 'kind': 'exception:MemoryError'})
            continue
        try:
            kind = limited(timeout, check, function, call)
        except CallTimeout:
            ARMED[0] = False
            reserve.clear()
            kind = 'timeout'
        except BaseException as exc:
            ARMED[0] = False
            reserve.clear()
            wanted = expected.get(call.get('raises'))
            if isinstance(wanted, type) and issubclass(wanted, BaseException):
                matched = isinstance(exc, wanted)
            else:
                matched = 'raises' in call and name_of(exc) == call['raises']
            kind = None if matched else 'exception:' + name_of(exc)
        if kind is None:
            result['passed'] += 1
        else:
            result['failures'].append({'index': index, 'kind': kind})
        if not reserve:      # take the reserve again, now that the failed call has let go of what it held
            try:
                reserve.append(bytearray(RESERVE))
            except MemoryError:      # the program holds the memory in its globals: drop them and stop calling it
                function = None
                namespace.clear()
                gc.collect()
    reserve.clear()
    real_stdout.write(json.dumps(result) + '\n')
    real_stdout.flush()
    os._exit(0)


if __name__ == '__main__':
    main()
