from src.data_quality import evaluate_data_quality

def test_evaluate_data_quality(sample_df):
    result = evaluate_data_quality(sample_df)

    assert "data_quality_score" in result
    assert "null_percentage" in result
    assert "outliers_count" in result

    assert isinstance(result["data_quality_score"], (int, float))
    assert result["data_quality_score"] <= 100
