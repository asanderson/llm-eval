"""Static checks of a generated program: parsing and inspection of the syntax tree only. Nothing here runs the code."""
import ast
import re

FENCE = re.compile(r'^[ \t]*```([A-Za-z0-9_+.#-]*)[ \t]*\r?\n(.*?)^[ \t]*```[ \t]*\r?$', re.MULTILINE | re.DOTALL)
FORBIDDEN_MODULES = frozenset({
    'os', 'sys', 'subprocess', 'socket', 'shutil', 'pathlib', 'importlib', 'ctypes', 'multiprocessing', 'threading',
    'signal', 'http', 'urllib', 'requests', 'builtins', 'pickle', 'marshal', 'code', 'codeop', 'pty', 'tempfile', 'glob',
    'resource', 'gc', 'inspect', 'asyncio', 'webbrowser', 'xmlrpc', 'ftplib', 'smtplib', 'sqlite3', 'io', 'select'})
FORBIDDEN_CALLS = frozenset({'eval', 'exec', 'compile', 'open', '__import__', 'input', 'globals', 'locals', 'vars',
                             'breakpoint', 'exit', 'quit', 'help'})
FORBIDDEN_ATTRIBUTES = frozenset({'__builtins__', '__subclasses__', '__globals__', '__code__', '__class__', '__bases__',
                                  '__mro__', '__dict__', '__import__', '__reduce__', '__reduce_ex__', '__loader__', '__spec__'})
FORBIDDEN_GLOBALS = frozenset({'__builtins__', '__import__', '__loader__', '__spec__'})


def extract_code(text, tags):
    """(code, blocks): the body of the first fenced block whose tag is one of `tags`, and the number of fenced blocks
    in the reply. `code` is None when no block carries such a tag: an untagged block is not read as code."""
    blocks = FENCE.findall(text)
    code = next((body for tag, body in blocks if tag.lower() in tags), None)
    return code, len(blocks)


def code_lines(code):
    """The lines that hold something other than white space."""
    return sum(1 for line in code.splitlines() if line.strip())


def _placeholder(body):
    """True for a body that does nothing: only a docstring, `pass`, `...` or `raise NotImplementedError`."""
    statements = list(body)
    if statements and isinstance(statements[0], ast.Expr) and isinstance(statements[0].value, ast.Constant) \
            and isinstance(statements[0].value.value, str):
        statements = statements[1:]
    for node in statements:
        if isinstance(node, ast.Pass):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and node.value.value is Ellipsis:
            continue
        if isinstance(node, ast.Raise) and node.exc is not None:
            name = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
            if isinstance(name, ast.Name) and name.id == 'NotImplementedError':
                continue
        return False
    return True


def analyze_python(code, task):
    """What the syntax tree of `code` shows about the task's contract. Every value is a fact about the text, never about
    its behaviour: a program that passes every check here can still compute the wrong answer, and the name lists are a
    courtesy check of the prompt's rules, not a sandbox."""
    result = {'parses': False, 'syntax_error': None, 'entry_point_defined': False, 'parameters_match': False,
              'placeholder_body': False, 'forbidden_names': [], 'code_lines': code_lines(code)}
    try:
        tree = ast.parse(code)
    except (SyntaxError, ValueError, RecursionError, MemoryError) as exc:
        result['syntax_error'] = type(exc).__name__
        return result
    result['parses'] = True
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or '']
        else:
            names = []
        for name in names:
            top = name.split('.')[0]
            if top in FORBIDDEN_MODULES:
                found.add('import ' + top)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
            found.add(node.func.id + '()')
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_ATTRIBUTES:
            found.add('.' + node.attr)
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_GLOBALS:
            found.add(node.id)
    entry = next((node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == task['entry_point']), None)
    if entry is not None:
        result['entry_point_defined'] = True
        arguments = entry.args
        names = [argument.arg for argument in arguments.posonlyargs + arguments.args]
        result['parameters_match'] = (names == list(task['parameters']) and arguments.vararg is None
                                      and arguments.kwarg is None and not arguments.kwonlyargs)
        result['placeholder_body'] = _placeholder(entry.body)
    result['forbidden_names'] = sorted(found)
    return result
