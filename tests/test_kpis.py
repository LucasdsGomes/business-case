from src.kpis import calculate_kpi

def test_calculate_kpi(sample_df):
    kpis = calculate_kpi(sample_df)

    assert "total_revenue" in kpis
    assert "average_ticket" in kpis
    assert "monthly_growth" in kpis

    assert kpis["total_revenue"] == 3000
    assert kpis["average_ticket"] > 0
    assert len(kpis["monthly_growth"]) >= 1
