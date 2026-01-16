from src.visualization import dataset_overview

def test_dataset_overview(sample_df):
    overview = dataset_overview(sample_df)

    assert overview["Número de linhas"] == 4
    assert overview["Número de colunas"] >= 5
    assert "Colunas Numéricas" in overview
    assert "Percentual de valores faltantes" in overview
