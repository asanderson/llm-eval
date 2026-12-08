"""Run the hidden tests of one generated module inside the grading container. Prints one JSON line and nothing else.

Usage: python -s -P run_tests.py SOLUTION.py TESTS.json ENTRY_POINT PER_CALL_TIMEOUT_S

The harness never imports this file: it is the container's entry point. It writes no files, opens no sockets and
reports no program output, only counts and failure kinds, so a generated program cannot smuggle text into a report."""
import json
import math
import os
import re
import signal
import sys

MEMORY_LIMIT = 768 * 2 ** 20      # below the container's limit: a program that fills memory gets a MemoryError, not a kill
NAME = re.compile(r'[A-Za-z_][A-Za-z0-9_]{0,63}')


class CallTimeout(BaseException):
    """Raised by the timer. Not an Exception, so that `except Exception` in a program does not swallow it."""


class Discard:
    """A stream that drops what a program prints."""

    def write(self, text):
        return len(text)

    def flush(self):
        pass


def _alarm(signum, frame):
    raise CallTimeout()


def limit(seconds):
    """Start the timer of one call, or stop it with 0. It fires again every second until it is stopped, so a program
    that swallows one timeout is interrupted again."""
    signal.setitimer(signal.ITIMER_REAL, seconds, 1 if seconds else 0)


def name_of(exc):
    """The class name of an exception when it is a plain identifier. A program can give a class any name."""
    name = type(exc).__name__
    return name if NAME.fullmatch(name) else 'other'


def same(actual, expected):
    if isinstance(expected, float) or isinstance(actual, float):
        return (isinstance(actual, (int, float)) and not isinstance(actual, bool) and isinstance(expected, (int, float))
                and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9))
    if isinstance(expected, list):
        return isinstance(actual, (list, tuple)) and len(actual) == len(expected) and all(same(a, e) for a, e in zip(actual, expected))
    if isinstance(expected, dict):
        return isinstance(actual, dict) and actual.keys() == expected.keys() and all(same(actual[k], expected[k]) for k in expected)
    return type(actual) is type(expected) and actual == expected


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
    result = {'total': len(calls), 'passed': 0, 'failures': [], 'load_error': None}
    real_stdout = sys.stdout
    sys.stdout = sys.stderr = Discard()
    signal.signal(signal.SIGALRM, _alarm)
    namespace = {'__name__': 'solution'}
    try:
        limit(timeout)
        exec(compile(source, 'solution.py', 'exec'), namespace)
        function = namespace.get(entry_point)
        if not callable(function):
            raise NameError(entry_point + ' is not defined')
        limit(0)
    except BaseException as exc:
        limit(0)
        result['load_error'] = name_of(exc)
        calls = []
    for index, call in enumerate(calls):
        kind = None
        try:
            limit(timeout)
            actual = function(*call['args'], **call.get('kwargs', {}))
            if 'raises' in call:
                kind = 'no_exception'
            elif not same(actual, call['expected']):      # still inside the time limit: a result can be an object of the program
                kind = 'wrong_result'
            limit(0)
        except CallTimeout:
            limit(0)
            kind = 'timeout'
        except BaseException as exc:
            limit(0)
            if not ('raises' in call and type(exc).__name__ == call['raises']):
                kind = 'exception:' + name_of(exc)
        if kind is None:
            result['passed'] += 1
        else:
            result['failures'].append({'index': index, 'kind': kind})
    real_stdout.write(json.dumps(result) + '\n')
    real_stdout.flush()
    os._exit(0)


if __name__ == '__main__':
    main()
