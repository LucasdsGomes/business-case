import pandas as pd
import pytest

@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "date": pd.to_datetime([
            "2024-01-01", "2024-01-15",
            "2024-02-01", "2024-02-15"
        ]),
        "product": ["A", "A", "B", "B"],
        "customer": ["X", "Y", "X", "Z"],
        "quantity": [1, 2, 3, 4],
        "price": [100, 200, 300, 400],
        "revenue": [100, 400, 900, 1600]
    })
