import pytest
import pandas as pd
from etl.extract import extract_csv

def test_extract_csv(tmp_path):
    csv_path = tmp_path / "data.csv"
    pd.DataFrame({
        "id": [1],
        "name": ["A"],
        "email": ["a@test.com"],
        "age": [25]
    }).to_csv(csv_path, index=False)

    df = extract_csv(csv_path)
    assert not df.empty
    assert "email" in df.columns

def test_extract_invalid_path():
    with pytest.raises(FileNotFoundError):
        extract_csv("nonexistent.csv")
