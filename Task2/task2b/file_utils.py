"""
Program purpose: file utility functions for Task 2B.
Laboratory work: Control Work 1, Task 2B.
Program version: 1.0.
Developer: Alexand-p.
Development date: 10.05.2026.
"""

from pathlib import Path
from zipfile import ZipFile


def read_text_from_file(file_path: str) -> str:
    """
    Reads text from a file.

    Args:
        file_path: Path to the source file.

    Returns:
        Text from the file.
    """
    try:
        return Path(file_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        raise FileNotFoundError(f"File '{file_path}' was not found.")
    except PermissionError:
        raise PermissionError(f"No permission to read file '{file_path}'.")


def write_text_to_file(file_path: str, text: str) -> None:
    """
    Writes text to a file.

    Args:
        file_path: Path to the result file.
        text: Text to write.
    """
    try:
        Path(file_path).write_text(text, encoding="utf-8")
    except PermissionError:
        raise PermissionError(f"No permission to write file '{file_path}'.")


def create_zip_archive(source_file: str, archive_file: str) -> list[str]:
    """
    Creates a ZIP archive with the result file.

    Args:
        source_file: File to archive.
        archive_file: ZIP archive path.

    Returns:
        Information about files inside the archive.
    """
    archive_info = []

    with ZipFile(archive_file, "w") as zip_file:
        zip_file.write(source_file)

    with ZipFile(archive_file, "r") as zip_file:
        for item in zip_file.infolist():
            archive_info.append(
                f"File in archive: {item.filename}, "
                f"compressed size: {item.compress_size} bytes, "
                f"original size: {item.file_size} bytes"
            )

    return archive_info