import streamlit as st
import pandas as pd
import plotly.express as px
import re
from datetime import datetime, timedelta

st.set_page_config(page_title="Dashboard Moroshima", page_icon="📊", layout="wide")

# Constantes
HORAS_OPERACAO = 2.47  # 148 min
HORAS_ALMOCO = 1.12    # 67 min
HORAS_PARADAS = 7.22   # 433 min

def limpar_dados(df):
    """Limpa e padroniza DataFrame"""
    df = df.fillna('')
    for col in df.columns:
        df[col] = df[col].astype(str).replace({
            'None': '', 'nan': '', 'NaT': '', '<NA>': '', 'null': ''
        })
        # Remove .0 desnecessário
        df[col] = df[col].apply(lambda x: x[:-2] if str(x).endswith('.0') else str(x))
    return df

def criar_grafico(df, x, y, titulo, tipo='bar', cores=None):
    """Cria gráficos padronizados"""
    if tipo == 'bar':
        fig = px.bar(df, x=x, y=y, title=titulo, color=y if cores is None else cores)
    elif tipo == 'pie':
        fig = px.pie(df, values=y, names=x, title=titulo, color_discrete_map=cores)
    elif tipo == 'line':
        fig = px.line(df, x=x, y=y, title=titulo, markers=True)

    fig.update_layout(height=500, showlegend=False if tipo=='bar' else True)
    return fig

# Título
st.title("📊 Dashboard Moroshima")

# Carrega dados
try:
    df_raw = pd.read_excel('Planilha Moroshima.xlsx')
except Exception as e:
    st.error(f"Erro: {e}")
    st.stop()

# Processa dados principais
df = df_raw.iloc[2:].copy() if len(df_raw) > 2 else df_raw.copy()
colunas = ['Data', 'Hora_Inicio', 'Hora_Fim', 'Op_Prensa', 'Op_Garra', 'Maquina', 'Ciclos', 'Status', 'Tempo_Min', 'Obs']
for i, col in enumerate(colunas[:len(df.columns)]):
    df[col] = df.iloc[:, i]

df = limpar_dados(df)

# Exibe a data da planilha
if 'Data' in df.columns and not df['Data'].empty:
    data_planilha = df['Data'].iloc[0]  # Pega a primeira data da coluna
    if data_planilha and data_planilha != '':
        try:
            data_formatada = pd.to_datetime(data_planilha).strftime('%d/%m/%Y')
        except:
            data_formatada = str(data_planilha)
        st.markdown(f"**Relatório do Dia: {data_formatada}**")

# df = df[~df['Hora_Inicio'].astype(str).str.contains('18:', na=False)]  # Removido filtro 18h

# Converte ciclos para numérico
try:
    df['Ciclos'] = pd.to_numeric(df['Ciclos'], errors='coerce').fillna(0)
except:
    df['Ciclos'] = 0

# === MÉTRICAS PRINCIPAIS ===
st.subheader("📊 Métricas de Produção")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("🔧 Operação", f"{HORAS_OPERACAO:.2f}h")
with col2:
    st.metric("⛔ Paradas", f"{HORAS_PARADAS:.2f}h") 
with col3:
    st.metric("�️ Almoço", f"{HORAS_ALMOCO:.2f}h")
with col4:
    total_ciclos = int(df['Ciclos'].sum())
    produtividade = total_ciclos / HORAS_OPERACAO if HORAS_OPERACAO > 0 else 0
    st.metric("⚙️ Produtividade", f"{produtividade:.1f} ciclos/h")

# === GRÁFICO PRINCIPAL: DISTRIBUIÇÃO DE TEMPO ===
metricas = pd.DataFrame({
    'Tipo': ['Operação', 'Paradas', 'Almoço'],
    'Horas': [HORAS_OPERACAO, HORAS_PARADAS, HORAS_ALMOCO]
})

cores_status = {'Operação': '#2E8B57', 'Paradas': '#DC143C', 'Almoço': '#FF8C00'}
fig_principal = criar_grafico(metricas, 'Tipo', 'Horas', 'Distribuição de Tempo (horas)', 'pie', cores_status)
st.plotly_chart(fig_principal, use_container_width=True, key="tempo_chart")

# === ANÁLISE DE PRODUTIVIDADE ===
if len(df[df['Ciclos'] > 0]) > 0:
    st.subheader("� Análise de Produtividade")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Timeline de produção
        df_tempo = df[df['Ciclos'] > 0].copy()
        if not df_tempo.empty:
            df_tempo['Hora'] = df_tempo['Hora_Inicio'].astype(str).str[:5]
            fig_tempo = criar_grafico(df_tempo, 'Hora', 'Ciclos', 'Produção por Horário', 'line')
            st.plotly_chart(fig_tempo, use_container_width=True, key="timeline_chart")
    
    with col2:
        # Ranking de duplas
        df_duplas = df[(df['Op_Prensa'] != '') & (df['Op_Garra'] != '') & (df['Ciclos'] > 0)].copy()
        if not df_duplas.empty:
            df_duplas['Dupla'] = df_duplas['Op_Prensa'] + ' + ' + df_duplas['Op_Garra']
            duplas_rank = df_duplas.groupby('Dupla')['Ciclos'].sum().reset_index().sort_values('Ciclos', ascending=False).head(5)
            
            fig_duplas = criar_grafico(duplas_rank, 'Dupla', 'Ciclos', 'Top Duplas', 'bar')
            st.plotly_chart(fig_duplas, use_container_width=True, key="duplas_chart")

# === DADOS DETALHADOS ===
with st.expander("📋 Dados Detalhados"):
    df_display = df[['Hora_Inicio', 'Hora_Fim', 'Ciclos', 'Op_Prensa', 'Op_Garra', 'Status', 'Obs']].copy()
    # Filtra dados até 18:00
    df_display = df_display[df_display['Hora_Inicio'].astype(str) <= '18:00']
    df_display = df_display[df_display != ''].dropna(how='all')
    st.dataframe(df_display, use_container_width=True)