import pandas as pd


def carregar_dados(uploaded_file):
    df = pd.read_excel(uploaded_file, engine="openpyxl")
    df.columns = df.columns.str.strip()
    df = df.fillna("")
    return df


def limpar_dados(df):
    df["Hora"] = df["Hora"].astype(str).str.strip()
    df["Observação"] = df["Observação"].astype(str).str.upper().str.strip()

    # Limpa operadores, se existirem
    for col in ["Op Prensa", "Op Garra"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    return df
