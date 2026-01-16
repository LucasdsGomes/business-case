def dataset_overview(df):
    return {
        "Número de linhas": df.shape[0],
        "Número de colunas": df.shape[1],
        "Colunas": list(df.columns),
        "Colunas Numéricas": list(df.select_dtypes(include="number").columns),
        "Percentual de valores faltantes": (
            df.isnull().mean() * 100
        ).round(2).to_dict()
    }
