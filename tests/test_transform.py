import pytest
import pandas as pd
from etl.transform import clean_data, validate_schema

def test_validate_schema_true():
    df = pd.DataFrame({"id":[1], "name":["A"], "email":["a@test.com"], "age":[25]})
    assert validate_schema(df)

def test_validate_schema_false():
    df = pd.DataFrame({"wrong":[1]})
    assert not validate_schema(df)

@pytest.mark.parametrize("email,expected", [
    ("UPPER@test.com", "upper@test.com"),
    ("lower@test.com", "lower@test.com"),
])
def test_clean_email(email, expected):
    df = pd.DataFrame({"id":[1], "name":["A"], "email":[email], "age":[25]})
    result = clean_data(df)
    assert result.iloc[0]["email"] == expected

def test_clean_null_age():
    df = pd.DataFrame({"id":[1], "name":["A"], "email":["a@test.com"], "age":[None]})
    result = clean_data(df)
    assert result.iloc[0]["age"] == 0

def test_clean_empty_dataframe():
    df = pd.DataFrame(columns=["id","name","email","age"])
    result = clean_data(df)
    assert result.empty
