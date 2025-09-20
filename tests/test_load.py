import pandas as pd
from etl.load import load_to_db
import sqlite3

def test_load_to_db(tmp_path):
    db_path = tmp_path / "test.db"
    df = pd.DataFrame({
        "id":[1],
        "name":["A"],
        "email":["a@test.com"],
        "age":[25]
    })

    result = load_to_db(df, db_path)
    assert result

    conn = sqlite3.connect(db_path)
    rows = conn.execute("SELECT * FROM customers").fetchall()
    conn.close()

    assert len(rows) == 1
