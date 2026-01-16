import pandas as pd 

def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)

    required_columns = {"date", "quantity", "price"}
    missing_cols = required_columns - set(df.columns)

    if missing_cols:
        raise ValueError(f"Colunas obrigatórias ausentes: {missing_cols}")
    
    df["date"] = pd.to_datetime(df["date"], errors='coerce')

    return df