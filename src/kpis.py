import pandas as pd


def calculate_kpi(df):
    kpis = {}
    
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    # Receita total
    df['revenue'] = df['quantity'] * df['price']
    kpis['total_revenue'] = df['revenue'].sum()

    # Ticket médio
    kpis['average_ticket'] = df['revenue'].mean()

    # Crescimento mensal
    df['month'] = df['date'].dt.to_period('M')
    monthly_revenue = df.groupby('month')['revenue'].sum()
    kpis['monthly_growth'] = monthly_revenue.pct_change().fillna(0).tolist()

    return kpis