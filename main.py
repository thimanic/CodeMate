import json
from pathlib import Path

from src.repository.scanner import scan_repository
from src.repository.file_analyzer import FileAnalyzer
from src.repository.code_analyzer import PythonCodeAnalyzer


APP_NAME = "CodeMate AI"
VERSION = "0.2.0"


def main():

    print("=" * 50)
    print(f"Welcome to {APP_NAME}")
    print(f"Version: {VERSION}")
    print("=" * 50)

    repository_path = input(
        "Enter repository path: "
    ).strip().strip('"')

    try:
        files = scan_repository(repository_path)

        root = Path(
            repository_path
        ).expanduser().resolve()

        report = {
            "repository": root.name,
            "total_files": len(files),
            "languages": {},
            "files": [],
        }

        for relative_path in files:

            file_path = root / relative_path

            try:
                metadata = FileAnalyzer(
                    file_path
                ).analyze()

            except OSError as error:
                report["files"].append({
                    "path": relative_path,
                    "error": str(error),
                })
                continue

            metadata["path"] = relative_path

            language = metadata["language"]

            report["languages"][language] = (
                report["languages"].get(language, 0) + 1
            )

            if language == "Python":
                metadata["code_analysis"] = (
                    PythonCodeAnalyzer(file_path).analyze()
                )

            report["files"].append(metadata)

        report_directory = (
            Path(__file__).resolve().parent
            / "data"
            / "reports"
        )

        report_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        report_path = (
            report_directory
            / "repository_report.json"
        )

        with report_path.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                report,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nRepository Analysis Results")
        print("-" * 50)

        print(f"Repository: {report['repository']}")
        print(f"Total files: {report['total_files']}")

        print("\nDetected Languages:")

        for language, count in report["languages"].items():
            print(f"{language}: {count}")

        print("\nReport saved successfully.")
        print(f"Location: {report_path}")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()