import streamlit as st

from data.data_loader import carregar_dados, limpar_dados
from charts.charts import (
    grafico_ocorrencias_por_hora,
    grafico_pizza_observacoes,
    grafico_operadores
)
from utils.helpers import validar_colunas, formatar_data

st.set_page_config(
    page_title="Análise Moroshima",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Análise de Dados Moroshima")

uploaded_file = st.file_uploader("Escolha um arquivo Excel", type=["xlsx"])

if uploaded_file:
    df = carregar_dados(uploaded_file)
    df = limpar_dados(df)

    validar_colunas(df, ["Data", "Hora", "Observação"])

    st.write(f"📅 Análise realizada em: {formatar_data(df)}")

    with st.expander("📄 Visualização dos Dados"):
        st.dataframe(df, use_container_width=True)

    st.sidebar.title("⚙️ Visualizações")

    graficos = st.sidebar.multiselect(
        "Escolha os gráficos:",
        [
            "Visão Geral",
            "Ocorrências por Hora",
            "Distribuição de Observações",
            "Operadores em Atividade"
        ],
        default=["Visão Geral", "Ocorrências por Hora"]
    )

    if "Visão Geral" in graficos:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total de Registros", len(df))
        col2.metric("Horas Únicas", df["Hora"].nunique())
        col3.metric("Tipos de Observação", df["Observação"].nunique())

    if "Ocorrências por Hora" in graficos:
        grafico_ocorrencias_por_hora(df)

    if "Distribuição de Observações" in graficos:
        grafico_pizza_observacoes(df)

    if "Operadores em Atividade" in graficos:
        grafico_operadores(df)
