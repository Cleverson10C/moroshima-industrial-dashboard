import plotly.express as px
import streamlit as st


def grafico_ocorrencias_por_hora(df):
    df_bar = (
        df.groupby(["Hora", "Observação"])
        .size()
        .reset_index(name="Total")
    )

    fig = px.bar(
        df_bar,
        x="Hora",
        y="Total",
        color="Observação",
        title="Ocorrências por Hora"
    )

    st.plotly_chart(fig, use_container_width=True)


def grafico_pizza_observacoes(df):
    resumo = df["Observação"].value_counts().reset_index()
    resumo.columns = ["Observação", "Total"]

    fig = px.pie(
        resumo,
        names="Observação",
        values="Total",
        hole=0.3
    )

    fig.update_traces(textinfo="percent+label")
    st.plotly_chart(fig, use_container_width=True)


def grafico_operadores(df):
    colunas_operadores = ["Op Prensa", "Op Garra"]

    # Verifica se ao menos uma coluna existe
    colunas_existentes = [c for c in colunas_operadores if c in df.columns]

    if not colunas_existentes:
        st.warning("Colunas de operador não encontradas.")
        return

    # Filtra apenas quando está OPERANDO
    df_operando = df[df["Observação"] == "OPERANDO"]

    # Junta os operadores das duas colunas em uma só
    operadores = (
        df_operando[colunas_existentes]
        .melt(value_name="Operadores")
        .dropna()
    )

    operadores = operadores[operadores["Operadores"] != ""]
    resumo = (
        operadores["Operadores"]
        .value_counts()
        .reset_index()
    )

    resumo.columns = ["Operadores", "Horas Trabalhadas"]

    fig = px.bar(
        resumo,
        x="Operadores",
        y="Horas Trabalhadas",
        title="Horas Trabalhadas por Operador (Prensa + Garra)"
    )

    st.plotly_chart(fig, use_container_width=True)
