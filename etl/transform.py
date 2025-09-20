import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(subset=["email"])                # drop rows without email
    df["email"] = df["email"].str.lower()
    df["age"] = df["age"].fillna(0).astype(int)     # fill null age
    return df

def validate_schema(df: pd.DataFrame) -> bool:
    expected_cols = {"id", "name", "email", "age"}
    return expected_cols.issubset(set(df.columns))
