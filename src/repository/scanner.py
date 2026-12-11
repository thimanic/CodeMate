
import os
from pathlib import Path


IGNORED_FOLDERS = {
    ".venv",
    "venv",
    ".git",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".vscode",
    "dist",
    "build",
    "reports",
}


def scan_repository(repository_path: str) -> list[str]:

    if not repository_path.strip():
        raise ValueError("Repository path cannot be empty.")

    root = Path(repository_path).expanduser().resolve()

    if not root.exists():
        raise FileNotFoundError("Repository does not exist.")

    if not root.is_dir():
        raise NotADirectoryError("Path is not a directory.")

    files = []

    for current_dir, directories, filenames in os.walk(
        root, followlinks=False
    ):

        directories[:] = [
            directory
            for directory in directories
            if directory not in IGNORED_FOLDERS
            and not (Path(current_dir) / directory).is_symlink()
        ]

        for filename in filenames:

            if filename == ".env" or filename.startswith(".env."):
                continue

            file_path = Path(current_dir) / filename

            if file_path.is_symlink() or not file_path.is_file():
                continue

            relative_path = file_path.relative_to(root)

            files.append(relative_path.as_posix())

    return sorted(files)
