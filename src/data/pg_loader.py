from typing import List, Optional, Dict, Any
import pandas as pd
from sqlalchemy import create_engine, text
from ..config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

def fetch_table(table: str, text_cols: List[str], where: Optional[str] = None, params: Optional[Dict[str, Any]] = None) -> pd.DataFrame:
    cols = ", ".join([f'"{c}"' for c in text_cols])
    sql = f"SELECT id, {cols} FROM {table}"
    if where:
        sql += f" WHERE {where}"
    with engine.begin() as conn:
        return pd.read_sql(text(sql), conn, params=params or {})
        