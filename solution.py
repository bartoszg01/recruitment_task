import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    
    col_pattern = r'[A-Za-z_]+'

    if not re.fullmatch(col_pattern,new_column):
        return pd.DataFrame()
    
    if not re.fullmatch(rf'\s*{col_pattern}\s*(?:[+\-*]\s*{col_pattern}\s*)+',role):
        return pd.DataFrame()
    
    # Task interpretation issue: should we validate columns which are not used in a function call? If so then:
    if any(not re.fullmatch(col_pattern, str(col)) for col in df.columns):
        return pd.DataFrame()
    
    try:
        df_copy = df.copy()
        df_copy[new_column] = df_copy.eval(role)

        return df_copy
    
    except Exception:
        return pd.DataFrame()