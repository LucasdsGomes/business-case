import tempfile
import streamlit as st
import pandas as pd
import json

from report import generate_report, generate_pdf_report
from kpis import calculate_kpi
from visualization import dataset_overview
from data_quality import evaluate_data_quality


# -------------------------------------------------
# CONFIGURAÇÃO DA PÁGINA
# -------------------------------------------------
st.set_page_config(
    page_title="Business Case Health Score Dashboard",
    page_icon="🚀",
    layout="wide",
)

st.title("🚀 Business Health Score Dashboard")
st.markdown(
    "Este dashboard avalia **performance de negócio** e **qualidade dos dados** "
    "para apoiar decisões estratégicas."
)

# -------------------------------------------------
# UPLOAD DO CSV
# -------------------------------------------------
uploaded_file = st.file_uploader("📂 Carregue seu arquivo CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # -------------------------------------------------
    # VISUALIZAÇÃO DOS DADOS
    # -------------------------------------------------
    st.subheader("📄 Visualização dos Dados")
    st.dataframe(df, use_container_width=True)

    if "show_advanced" not in st.session_state:
        st.session_state.show_advanced = False

    if st.button("👨‍💻 Mostrar estatísticas avançadas (dev)"):
        st.session_state.show_advanced = not st.session_state.show_advanced

    if st.session_state.show_advanced:
        overview = dataset_overview(df)
        st.markdown("### 📌 Visão Geral do Dataset")
        st.json(overview)

    st.divider()

    # -------------------------------------------------
    # KPIs PRINCIPAIS
    # -------------------------------------------------
    st.subheader("📊 KPIs Principais")

    kpis = calculate_kpi(df)

    col1, col2 = st.columns(2)
    col1.metric("💰 Receita Total", f"R$ {kpis['total_revenue']:.2f}")
    col2.metric("🧾 Ticket Médio", f"R$ {kpis['average_ticket']:.2f}")

    st.markdown("### 📈 Crescimento Mensal da Receita")
    st.line_chart(kpis["monthly_growth"], height=300)

    st.divider()

    # -------------------------------------------------
    # QUALIDADE DE DADOS
    # -------------------------------------------------
    st.subheader("🧠 Qualidade de Dados — Health Score")

    quality_result = evaluate_data_quality(df)
    score = quality_result["data_quality_score"]

    st.progress(score / 100)

    if score >= 90:
        st.success(f"Score de Qualidade: {score} — Excelente")
    elif score >= 70:
        st.warning(f"Score de Qualidade: {score} — Atenção")
    else:
        st.error(f"Score de Qualidade: {score} — Crítico")

    st.markdown("### ⚠️ Penalidades Aplicadas")

    col1, col2, col3 = st.columns(3)

    # Valores nulos
    with col1:
        st.markdown("**Valores Nulos (%)**")
        null_df = pd.DataFrame.from_dict(
            quality_result["null_percentage"],
            orient="index",
            columns=["Percentual"]
        )
        st.dataframe(null_df, use_container_width=True)

    # Datas
    with col2:
        st.markdown("**Problemas com Datas**")
        st.metric("Datas inválidas", quality_result["invalid_dates"])
        st.metric("Datas futuras", quality_result["future_dates"])

    # Outliers
    with col3:
        st.markdown("**Outliers**")
        st.metric("Quantidade", quality_result["outliers_count"])
        st.metric("Percentual (%)", quality_result["outliers_percentage"])

    st.markdown("### 🧠 Interpretação Automática")

    if score == 100:
        st.info("Dataset saudável e pronto para análises e decisões de negócio.")
    elif quality_result["outliers_percentage"] > 5:
        st.warning("Alta presença de outliers pode distorcer análises.")
    elif sum(quality_result["null_percentage"].values()) > 0:
        st.warning("Valores nulos em colunas críticas afetam a confiabilidade.")
    else:
        st.info("Dataset com pequenas inconsistências.")

    st.divider()

    # -------------------------------------------------
    # EXPORTAÇÃO DE RELATÓRIOS
    # -------------------------------------------------
    st.subheader("📤 Exportar Relatórios")

    report = generate_report(df, kpis, quality_result)

    # JSON
    report_json = json.dumps(report, indent=4, ensure_ascii=False, default=str)
    st.download_button(
        label="📄 Baixar Relatório (JSON)",
        data=report_json,
        file_name="business_health_report.json",
        mime="application/json",
    )

    # PDF
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        generate_pdf_report(tmp.name, kpis, quality_result)

        with open(tmp.name, "rb") as f:
            st.download_button(
                label="📥 Baixar Relatório Executivo (PDF)",
                data=f,
                file_name="business_health_report.pdf",
                mime="application/pdf",
            )
