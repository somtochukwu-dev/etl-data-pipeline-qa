import sqlite3
import pandas as pd

def load_to_db(df: pd.DataFrame, db_path="customers.db"):
    conn = sqlite3.connect(db_path)
    df.to_sql("customers", conn, if_exists="replace", index=False)
    conn.close()
    return True
