import ast
from pathlib import Path

from .file_analyzer import MAX_FILE_BYTES


class PythonCodeAnalyzer:

    def __init__(self, file_path: Path):
        self.path = file_path

    def analyze(self) -> dict:

        result = {
            "status": "ok",
            "functions": [],
            "classes": [],
            "imports": [],
            "error": None,
        }

        try:
            with self.path.open("rb") as file:
                source = file.read(MAX_FILE_BYTES + 1)

            if len(source) > MAX_FILE_BYTES:
                result["status"] = "skipped"
                return result

            tree = ast.parse(
                source,
                filename=self.path.name
            )

        except (
            SyntaxError,
            ValueError,
            UnicodeError,
            OSError
        ) as error:

            result["status"] = "error"
            result["error"] = str(error)

            return result

        for node in ast.walk(tree):

            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            ):
                result["functions"].append({
                    "name": node.name,
                    "line": node.lineno,
                })

            elif isinstance(node, ast.ClassDef):
                result["classes"].append({
                    "name": node.name,
                    "line": node.lineno,
                })

            elif isinstance(node, ast.Import):
                result["imports"].extend(
                    alias.name for alias in node.names
                )

            elif isinstance(node, ast.ImportFrom):
                result["imports"].append(
                    "." * node.level + (node.module or "")
                )

        result["imports"] = sorted(
            set(result["imports"])
        )

        return result