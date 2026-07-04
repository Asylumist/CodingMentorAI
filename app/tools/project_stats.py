import ast


def project_stats(code):

    tree = ast.parse(code)

    functions = 0
    classes = 0

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            functions += 1

        elif isinstance(node, ast.ClassDef):
            classes += 1

    return {
        "Lines": len(code.splitlines()),
        "Functions": functions,
        "Classes": classes,
        "Characters": len(code),
    }