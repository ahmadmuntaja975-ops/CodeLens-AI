"""Inspect Python source with the standard AST without importing the target."""
import ast
import json
import sys
import tokenize


def review(source):
    tree = ast.parse(source)
    issues = []
    functions = []

    def flag(node, message):
        issues.append(dict(line=node.lineno, message=message))

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            doc = ast.get_docstring(node)
            functions.append(dict(name=node.name, line=node.lineno, doc=doc,
                                  arguments=ast.unparse(node.args)))
            if not doc:
                flag(node, 'Missing docstring')
            for default in node.args.defaults + node.args.kw_defaults:
                if isinstance(default, (ast.List, ast.Set, ast.Dict)):
                    flag(default, 'Mutable default')
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            flag(node, 'Bare exception')
        if isinstance(node, ast.Return) and isinstance(node.value, ast.Call):
            fn = node.value.func
            if isinstance(fn, ast.Attribute) and fn.attr in ('append', 'sort', 'reverse', 'extend'):
                flag(node, 'Check return of in-place method')
        if isinstance(node, ast.Compare):
            for left, op, right in zip([node.left] + node.comparators, node.ops, node.comparators):
                if isinstance(op, (ast.Eq, ast.NotEq)) and any(
                    isinstance(x, ast.Constant) and x.value is None for x in (left, right)
                ):
                    flag(node, 'Use identity for None')
    return dict(functions=functions, findings=sorted(issues, key=lambda x: x['line']))


if __name__ == '__main__':
    with tokenize.open(sys.argv[1]) as file:
        try:
            print(json.dumps(review(file.read()), indent=2))
        except SyntaxError as error:
            sys.exit(f'Line {error.lineno} — {error.msg}')
