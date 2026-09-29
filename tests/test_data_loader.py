from pathlib import Path

import pandas as pd
import pytest

from src.data_loader import load_data


def test_load_data_reads_csv(tmp_path: Path) -> None:
    path = tmp_path / "sample.csv"
    path.write_text("value\n1\n2\n", encoding="utf-8")

    result = load_data(path)

    assert result["value"].tolist() == [1, 2]


def test_load_data_rejects_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_data(tmp_path / "missing.csv")


def test_load_data_handles_latin1(tmp_path: Path) -> None:
    path = tmp_path / "latin1.csv"
    pd.DataFrame({"name": ["André"]}).to_csv(path, index=False, encoding="latin-1")

    result = load_data(path)

    assert result.loc[0, "name"] == "André"
