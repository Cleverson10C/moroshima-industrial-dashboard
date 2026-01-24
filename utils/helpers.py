import streamlit as st


def validar_colunas(df, colunas_obrigatorias):
    """
    Valida se o DataFrame possui todas as colunas obrigatórias.
    """
    colunas_faltantes = set(colunas_obrigatorias) - set(df.columns)

    if colunas_faltantes:
        st.error(
            f"❌ A planilha está faltando as colunas: {', '.join(colunas_faltantes)}"
        )
        st.stop()


def formatar_data(df):
    """
    Retorna a data formatada a partir da coluna 'Data', se existir.
    """
    if "Data" in df.columns and not df["Data"].empty:
        try:
            return df["Data"].iloc[0].strftime("%d/%m/%Y")
        except Exception:
            return "Data inválida"

    return "Data não informada"
