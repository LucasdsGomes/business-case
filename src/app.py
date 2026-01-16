import streamlit as st
import pandas as pd
import data_quality

from kpis import calculate_kpi
from visualization import dataset_overview
from data_quality import evaluate_data_quality

st.set_page_config(
    page_title="Business Case Health Score Dashboard",
    page_icon="🚀",
    layout="wide",
)

uploaded_file = st.file_uploader("Carregue seu arquivo CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Overview
    st.subheader("Visualização dos Dados")
    st.dataframe(df)
    
    if "show_advanced" not in st.session_state:
        st.session_state.show_advanced = False

    if st.button("Mostrar estatísticas avançadas para desenvolvedores"):
        st.session_state.show_advanced = not st.session_state.show_advanced

    if st.session_state.show_advanced:
        overview = dataset_overview(df)
        st.write(overview)

    # KPI's Principais
    st.subheader("KPI's Principais")
    kpis = calculate_kpi(df)
    st.metric("Receita Total", f"R$ {kpis['total_revenue']:.2f}")
    st.metric("Ticket Médio", f"R$ {kpis['average_ticket']:.2f}")
    st.line_chart(kpis['monthly_growth'], height=300)

    # Análise de concentração de vendas
    st.subheader("Qualidade de Dados - Health Score")

    data_quality = evaluate_data_quality(df)

    score = data_quality["data_quality_score"]

    if score >= 90:
        st.success(f"Score de Qualidade: {score}")
    elif score >= 70:
        st.warning(f"Score de Qualidade: {score}")
    else:
        st.error(f"Score de Qualidade: {score}")

    st.markdown("### Penalidades aplicadas")

    col1, col2, col3 = st.columns(3)

    # Valores nulos
    with col1:
        st.markdown("**Valores nulos (%)**")
        st.json(data_quality["null_percentage"])

    # Datas
    with col2:
        st.markdown("**Problemas de datas**")
        st.metric("Datas inválidas", data_quality["invalid_dates"])
        st.metric("Datas futuras", data_quality["future_dates"])

    # Outliers
    with col3:
        st.markdown("**Outliers**")
        st.metric("Quantidade", data_quality["outliers_count"])
        st.metric("Percentual (%)", data_quality["outliers_percentage"])

    st.markdown("### Interpretação automática")

    if data_quality["data_quality_score"] == 100:
        st.info("Dataset sem penalidades detectadas. Pronto para análises.")
    elif data_quality["outliers_percentage"] > 5:
        st.warning("Alta presença de outliers pode distorcer análises.")
    elif sum(data_quality["null_percentage"].values()) > 0:
        st.warning("Valores nulos em colunas críticas afetam a confiabilidade.")
    else:
        st.info("Dataset com pequenas inconsistências.")

        

