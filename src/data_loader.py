"""Utilities for loading datasets."""

from pathlib import Path

import pandas as pd


def load_data(path: str | Path) -> pd.DataFrame:
    """Load a CSV dataset from the given path and return it as a DataFrame."""
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not file_path.is_file():
        raise ValueError(f"Expected a file path, got: {file_path}")

    encodings_to_try = ["utf-8", "latin-1", "cp1252"]

    for encoding in encodings_to_try:
        try:
            return pd.read_csv(file_path, encoding=encoding)
        except UnicodeDecodeError:
            continue
        except pd.errors.EmptyDataError as exc:
            raise ValueError(f"The file is empty: {file_path}") from exc
        except pd.errors.ParserError as exc:
            raise ValueError(f"Failed to parse CSV file: {file_path}") from exc
        except Exception as exc:
            raise RuntimeError(f"Unexpected error while loading data: {file_path}") from exc

    raise ValueError(f"Unable to decode file with supported encodings: {file_path}")
