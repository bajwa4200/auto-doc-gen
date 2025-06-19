import ast
from pathlib import Path

def doc_module(source: str) -> str:
    tree = ast.parse(source)
    lines = ["# Module documentation", ""]
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            doc = ast.get_docstring(node) or "No docstring."
            lines.append(f"## `{node.name}`")
            lines.append(doc)
            lines.append("")
        elif isinstance(node, ast.ClassDef):
            doc = ast.get_docstring(node) or "No docstring."
            lines.append(f"## class `{node.name}`")
            lines.append(doc)
            lines.append("")
    return "\n".join(lines)

def doc_file(path: Path) -> str:
    return doc_module(path.read_text(encoding="utf-8"))
