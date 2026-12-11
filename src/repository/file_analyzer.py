from pathlib import Path


LANGUAGES = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".jsx": "JavaScript",
    ".tsx": "TypeScript",
    ".java": "Java",
    ".html": "HTML",
    ".css": "CSS",
    ".sql": "SQL",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".md": "Markdown",
    ".txt": "Plain text",
    ".tf": "Terraform",
}

MAX_FILE_BYTES = 1_000_000


class FileAnalyzer:

    def __init__(self, file_path: Path):
        self.path = file_path

    def analyze(self) -> dict:

        size = self.path.stat().st_size

        language = LANGUAGES.get(
            self.path.suffix.lower(),
            "Unknown"
        )

        result = {
            "name": self.path.name,
            "language": language,
            "size_bytes": size,
            "total_lines": None,
            "non_empty_lines": None,
            "read_status": "skipped",
        }

        if language == "Unknown" or size > MAX_FILE_BYTES:
            return result

        try:
            with self.path.open("rb") as file:
                raw = file.read(MAX_FILE_BYTES + 1)

            if len(raw) > MAX_FILE_BYTES:
                return result

            text = raw.decode("utf-8-sig")

        except (OSError, UnicodeError):
            result["read_status"] = "unreadable"
            return result

        lines = text.splitlines()

        result["total_lines"] = len(lines)

        result["non_empty_lines"] = sum(
            bool(line.strip()) for line in lines
        )

        result["read_status"] = "ok"

        return result