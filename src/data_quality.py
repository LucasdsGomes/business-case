import pandas as pd
import numpy as np

def evaluate_data_quality(df: pd.DataFrame) -> dict:
    quality = {}

    # 1️⃣ Valores não nulos (colunas críticas)
    critical_columns = ['customer', 'date', 'quantity', 'price']
    null_percent = (
        df[critical_columns]
        .isnull()
        .mean()
        .mul(100)
        .to_dict()
    )
    quality['null_percentage'] = null_percent

    # 2️⃣ Datas consistentes
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    invalid_dates = df['date'].isna().sum()
    future_dates = (df['date'] > pd.Timestamp.today()).sum()

    quality['invalid_dates'] = int(invalid_dates)
    quality['future_dates'] = int(future_dates)

    # 3️⃣ Outliers padronizados (IQR)
    if 'revenue' not in df.columns:
        df['revenue'] = df['quantity'] * df['price']

    q1 = df['revenue'].quantile(0.25)
    q3 = df['revenue'].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers_count = df[
        (df['revenue'] < lower) | (df['revenue'] > upper)
    ].shape[0]

    quality['outliers_count'] = int(outliers_count)
    quality['outliers_percentage'] = round(
        (outliers_count / len(df)) * 100, 2
    )

    # 4️⃣ Score geral de qualidade (simples e explicável)
    score = 100
    score -= sum(null_percent.values())
    score -= (invalid_dates / len(df)) * 100
    score -= quality['outliers_percentage']

    quality['data_quality_score'] = max(round(score, 2), 0)

    return quality
