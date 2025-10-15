import re
import pandas as pd
import streamlit as st
import plotly.express as px
from datetime import datetime, timedelta
import io

# Configuração da página
st.set_page_config(page_title='Análise de Ciclos', page_icon='📊', layout='wide')

# Cores para os gráficos
CORES = {
    'prensa': '#181ED5',
    'garra': '#A90838', 
    'operacao': '#E1CC0E',
    'parada': '#DA6034'
}

# Função para limpar dados
def limpar_dados(df):
    """Remove valores None/NaN e formata números inteiros"""
    def limpar_valor(val):
        if pd.isna(val):
            return ''
        texto = str(val).strip()
        if texto.lower() in {'none', 'nan', 'nat', '<na>'}:
            return ''
        # Remove .0 de números inteiros (ex: 4.0 -> 4)
        if re.fullmatch(r'-?\d+\.0', texto):
            texto = texto[:-2]
        return texto
    
    resultado = df.copy()
    for coluna in resultado.columns:
        resultado[coluna] = resultado[coluna].map(limpar_valor)
    return resultado

# Função para ler planilha
def carregar_dados(arquivo='Planilha Moroshima.xlsx'):
    """Carrega dados da planilha Excel"""
    planilha = pd.read_excel(arquivo)
    
    # Extrai data do relatório
    try:
        data_relatorio = pd.to_datetime(planilha.iloc[0, 0])
    except:
        data_relatorio = None
    
    # Extrai dados principais
    dados = planilha.iloc[2:].copy()
    dados.columns = planilha.iloc[1].tolist()
    
    return dados, data_relatorio

# Função para agrupar dados por operador
def agrupar_por_operador(dados, coluna_operador):
    """Agrupa ciclos por operador"""
    agrupado = (dados.groupby(coluna_operador, dropna=True)['ciclos']
                .sum().reset_index()
                .rename(columns={'ciclos': 'total_ciclos', coluna_operador: 'operador'}))
    return agrupado[agrupado['total_ciclos'] > 0].sort_values('total_ciclos', ascending=False)

# Função para converter tempo de parada
def converter_tempo_parada(valor):
    """Converte tempo de parada para minutos"""
    if pd.isna(valor):
        return 0
    
    texto = str(valor).strip().upper()
    if not texto:
        return 0
    
    try:
        # Formato como "2H30M"
        if 'H' in texto or 'M' in texto:
            horas = int(re.search(r'(\d+)H', texto).group(1)) if 'H' in texto else 0
            minutos = int(re.search(r'(\d+)M', texto).group(1)) if 'M' in texto else 0
            return horas * 60 + minutos
        # Formato numérico simples
        return int(float(texto))
    except:
        return 0

# Função para extrair horário das observações
def extrair_horario(padroes, observacoes):
    """Extrai horário específico das observações usando regex"""
    for obs in observacoes:
        for padrao in padroes:
            match = re.search(padrao, str(obs), flags=re.IGNORECASE)
            if match:
                try:
                    return datetime.strptime(match.group(1), '%H:%M')
                except:
                    continue
    return None

# Função principal
def main():
    # Carrega e processa dados
    dados_brutos, data_relatorio = carregar_dados()
    
    # Remove linha TOTAL e converte ciclos
    dados = dados_brutos[dados_brutos['HORA INÍCIO'] != 'TOTAL'].copy()
    dados['ciclos'] = pd.to_numeric(dados['CICLOS'], errors='coerce').astype('Int64')
    dados_validos = dados[dados['ciclos'] > 0].copy()
    
    # Título e data
    st.title('📊 Análise de Ciclos - Prensa Moroshima')
    
    meses = {1:'janeiro', 2:'fevereiro', 3:'março', 4:'abril', 5:'maio', 6:'junho',
             7:'julho', 8:'agosto', 9:'setembro', 10:'outubro', 11:'novembro', 12:'dezembro'}
    
    if data_relatorio:
        data_formatada = f"{data_relatorio.day:02d} de {meses.get(data_relatorio.month, '')} de {data_relatorio.year}"
    else:
        data_formatada = 'Data não identificada'
    
    st.markdown(f"**📅 Data do Relatório: {data_formatada}**")
    st.markdown('---')
    
    # Sidebar - Configurações
    with st.sidebar:
        st.header('⚙️ Configurações')
        
        # Altura dos gráficos
        altura_operadores = st.slider('Altura - Operadores', 300, 900, 450, step=10)
        altura_duplas = st.slider('Altura - Duplas', 300, 900, 380, step=10)
        altura_pizza = st.slider('Altura - Pizza Tempo', 300, 900, 360, step=10)
        
        # Largura dos gráficos
        largura_operadores = st.slider('Largura - Operadores', 400, 1600, 900, step=20)
        largura_duplas = st.slider('Largura - Duplas', 400, 1600, 900, step=20)
        largura_pizza = st.slider('Largura - Pizza Tempo', 300, 1200, 600, step=20)
        
        usar_largura_auto = st.checkbox('Largura automática', value=True)
    
    # SEÇÃO 1: Gráfico de Operadores
    st.subheader('🔧 Ciclos por Operador')
    col1, col2 = st.columns([2, 1])
    
    # Agrupa dados por operador
    operadores_prensa = agrupar_por_operador(dados_validos, 'OP.PRENSA')
    operadores_garra = agrupar_por_operador(dados_validos, 'OP.GARRA')
    
    # Combina dados prensa + garra
    dados_operadores = pd.concat([
        operadores_prensa.assign(tipo='Prensa'),
        operadores_garra.assign(tipo='Garra')
    ], ignore_index=True)
    
    with col1:
        if dados_operadores.empty:
            st.info('Nenhum dado encontrado.')
        else:
            # Gráfico de barras
            fig_ops = px.bar(
                dados_operadores,
                x='operador', y='total_ciclos', color='tipo',
                color_discrete_map={'Prensa': CORES['prensa'], 'Garra': CORES['garra']},
                title='Total de Ciclos por Operador'
            )
            fig_ops.update_layout(height=altura_operadores, xaxis={'tickangle': -35})
            if not usar_largura_auto:
                fig_ops.update_layout(width=largura_operadores)
            fig_ops.update_traces(texttemplate='%{y}', textposition='outside')
            
            st.plotly_chart(fig_ops, use_container_width=usar_largura_auto)
          
    
    with col2:
        st.subheader('📈 Resumo')
        
        # Métricas prensa
        if not operadores_prensa.empty:
            st.markdown('**🔧 Prensa:**')
            for _, linha in operadores_prensa.iterrows():
                st.metric(f"👷 {linha['operador']}", f"{int(linha['total_ciclos'])}")
        
        # Métricas garra
        if not operadores_garra.empty:
            st.markdown('**🦾 Garra:**')
            for _, linha in operadores_garra.iterrows():
                st.metric(f"🦾 {linha['operador']}", f"{int(linha['total_ciclos'])}")
        
        # Total geral
        total_ciclos = int(dados_validos['ciclos'].sum()) if not dados_validos.empty else 0
        st.metric('🎯 Total Geral', total_ciclos)
    
    # SEÇÃO 2: Gráfico de Duplas
    st.markdown('---')
    st.subheader('👥 Duplas de Trabalho')
    
    if dados_validos.empty:
        st.info('Sem dados para análise de duplas.')
    else:
        # Cria duplas
        duplas = (dados_validos.assign(
            dupla=dados_validos['OP.PRENSA'].astype(str) + ' + ' + dados_validos['OP.GARRA'].astype(str)
        ).groupby('dupla')['ciclos'].sum().reset_index()
         .rename(columns={'ciclos': 'total_ciclos'})
         .query('total_ciclos > 0')
         .sort_values('total_ciclos', ascending=False))
        
        # Remove duplas inválidas
        duplas = duplas[~duplas['dupla'].str.contains('nan', case=False, na=False)]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            if duplas.empty:
                st.info('Nenhuma dupla válida encontrada.')
            else:
                # Gráfico de duplas
                fig_duplas = px.bar(
                    duplas,
                    x='dupla', y='total_ciclos', color='total_ciclos',
                    color_continuous_scale='Plasma',
                    title='Ciclos por Dupla'
                )
                fig_duplas.update_layout(height=altura_duplas, xaxis={'tickangle': -35})
                if not usar_largura_auto:
                    fig_duplas.update_layout(width=largura_duplas)
                fig_duplas.update_traces(texttemplate='%{y}', textposition='outside')
                
                st.plotly_chart(fig_duplas, use_container_width=usar_largura_auto)
        with col2:
            st.subheader('📈 Resumo')
            for i, (_, linha) in enumerate(duplas.iterrows(), 1):
                medalha = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else '👥'
                st.metric(f"{medalha} {linha['dupla']}", int(linha['total_ciclos']))
    
    # SEÇÃO 3: Análise de Tempo
    st.markdown('---')
    st.subheader('⏱️ Análise de Tempo')
    
    # Processa tempos de parada
    colunas_trabalho = ['ciclos', 'OP.PRENSA', 'OP.GARRA', 'PARADAS/MIN', 'OBSERVAÇÃO']
    dados_com_atividade = dados[dados[colunas_trabalho].apply(
        lambda linha: any(str(val).strip() for val in linha if pd.notna(val)), axis=1
    )].copy()
    
    # Extrai horários de início e fim
    observacoes = dados['OBSERVAÇÃO'].dropna().astype(str)
    horario_inicio = extrair_horario([r'in[ií]c[ií]o\s*(\d{1,2}:\d{2})'], observacoes)
    horario_fim = extrair_horario([r'finalizad[oa]\s*(\d{1,2}:\d{2})'], observacoes)
    
    # Valores padrão se não encontrar
    if not horario_inicio and not dados_validos.empty:
        try:
            primeira_hora = str(dados_validos.iloc[0]['HORA INÍCIO']).split(':')[:2]
            horario_inicio = datetime.strptime(':'.join(primeira_hora), '%H:%M')
        except:
            pass
    
    if not horario_fim:
        # Define horário fixo de fim como 17:55
        horario_fim = datetime.strptime('17:55', '%H:%M')
    
    # Calcula duração efetiva
    if horario_inicio and horario_fim and horario_fim > horario_inicio:
        duracao_minutos = int((horario_fim - horario_inicio).total_seconds() // 60)
    else:
        duracao_minutos = 60 if horario_inicio else len(dados_com_atividade) * 60
    
    # Processa paradas
    dados_com_atividade['minutos_parada'] = dados_com_atividade['PARADAS/MIN'].apply(converter_tempo_parada)
    dados_com_atividade['parada_total'] = dados_com_atividade['minutos_parada']
    
    # Horas sem ciclos = parada total
    sem_ciclos = (dados_com_atividade['ciclos'].fillna(0) == 0) & (dados_com_atividade['minutos_parada'] == 0)
    dados_com_atividade.loc[sem_ciclos, 'parada_total'] = 60
    
    total_paradas = dados_com_atividade['parada_total'].sum()
    tempo_operacao = max(duracao_minutos - total_paradas, 0)
    
    percentual_parada = (total_paradas / duracao_minutos * 100) if duracao_minutos else 0
    percentual_operacao = 100 - percentual_parada
    
    # Gráfico pizza + métricas
    col1, col2 = st.columns(2)
    
    with col1:
        dados_pizza = pd.DataFrame({
            'Status': ['Em Operação', 'Parada'],
            'Percentual': [percentual_operacao, percentual_parada]
        })
        
        fig_pizza = px.pie(
            dados_pizza, values='Percentual', names='Status',
            title='Distribuição do Tempo',
            color_discrete_map={'Em Operação': CORES['operacao'], 'Parada': CORES['parada']}
        )
        fig_pizza.update_traces(texttemplate='%{percent}', textposition='inside')
        fig_pizza.update_layout(height=altura_pizza)
        if not usar_largura_auto:
            fig_pizza.update_layout(width=largura_pizza)
        
        st.plotly_chart(fig_pizza, use_container_width=usar_largura_auto)
        
    with col2:
        st.subheader('📊 Métricas')
        
        inicio_txt = horario_inicio.strftime('%H:%M') if horario_inicio else '—'
        fim_txt = horario_fim.strftime('%H:%M') if horario_fim else '—'
        
        st.metric("🕒 Início", inicio_txt)
        st.metric("🏁 Fim", fim_txt)
        st.metric("⏱️ Duração", f"{duracao_minutos // 60}h {duracao_minutos % 60}m")
        st.metric("🔧 Operação", f"{tempo_operacao // 60}h {tempo_operacao % 60}m")
        st.metric("⛔ Paradas", f"{int(total_paradas)} min ({percentual_parada:.1f}%)")
        
        if duracao_minutos > 0:
            produtividade = dados_validos['ciclos'].sum() / (duracao_minutos / 60)
            st.metric("⚙️ Produtividade", f"{produtividade:.1f} ciclos/h")
    
    # SEÇÃO 4: Tabelas de Detalhes
    st.markdown('---')
    st.subheader('📋 Detalhes das Paradas')
    
    paradas_detalhadas = dados_com_atividade[dados_com_atividade['parada_total'] > 0][
        ['HORA INÍCIO', 'parada_total', 'OBSERVAÇÃO']
    ].copy()
    
    if not paradas_detalhadas.empty:
        paradas_detalhadas['Tempo'] = paradas_detalhadas['parada_total'].apply(
            lambda x: f"{x//60}h {x%60}m" if x >= 60 else f"{int(x)}m"
        )
        tabela_paradas = limpar_dados(paradas_detalhadas[['HORA INÍCIO', 'Tempo', 'OBSERVAÇÃO']])
        st.dataframe(tabela_paradas, use_container_width=True)
    else:
        st.info('Nenhuma parada registrada.')
    
    # Resumo geral
    st.subheader('📋 Resumo Geral por Hora')
    tabela_resumo = dados[['HORA INÍCIO', 'ciclos', 'OP.PRENSA', 'OP.GARRA', 'OBSERVAÇÃO']].copy()
    tabela_resumo_limpa = limpar_dados(tabela_resumo)
    st.dataframe(tabela_resumo_limpa, use_container_width=True)

if __name__ == "__main__":
    main()