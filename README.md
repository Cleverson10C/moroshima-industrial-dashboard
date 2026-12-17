# 🏭 Painel Industrial Moroshima

<p align="center">
  <a href="docs/images/industrial.webp"><img src="docs/images/industrial.webp" alt="Dashboard Streamlit de análise operacional industrial" width="47%"></a>
  <a href="docs/images/industrial-distribuicao.webp"><img src="docs/images/industrial-distribuicao.webp" alt="Gráfico de distribuição das observações de turno no Dashboard Industrial" width="47%"></a>
</p>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-C73535?style=for-the-badge&logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge)

## 📋 Sobre o projeto

O **Painel Industrial Moroshima** transforma registros de turno em informações sobre a distribuição das ocorrências e a atividade dos operadores.

### Como funciona na prática

1. Envie uma planilha Excel com os registros de operação. O painel limpa os dados, verifica as colunas esperadas e mostra uma prévia dos registros.
2. Escolha as visualizações na barra lateral para acompanhar ocorrências por hora, tipos de observação e atividade dos operadores.

### Como o projeto é construído

O Streamlit exibe a aplicação, o pandas prepara os dados e o Plotly cria os gráficos interativos.

---

## ✨ Funcionalidades

* Upload de planilhas Excel (`.xlsx`)
* Visualização do DataFrame carregado
* Validação automática das colunas obrigatórias
* KPIs (Visão Geral)
* Gráficos interativos:

  * Ocorrências por Hora
  * Distribuição de Observações (Pizza)
  * Horas Trabalhadas por Operador (Prensa + Garra)
* Sidebar para seleção dinâmica de gráficos
* Código modular e organizado

---

## 🗂️ Estrutura do projeto

```text
moroshima-industrial-dashboard/
├── app.py              # Painel Streamlit e upload da planilha
├── data/               # Importação e preparação dos registros de turno
│   └── data_loader.py  # Leitura e limpeza dos dados
├── charts/             # Visualizações do painel industrial
│   └── charts.py       # Gráficos de ocorrências, observações e operadores
├── utils/              # Funções auxiliares compartilhadas
│   └── helpers.py      # Validação de colunas e formatação de datas
├── docs/               # Arquivos de apoio à documentação
│   └── images/         # Capturas do painel exibidas no README
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação do projeto
```

## 📥 Formato Esperado da Planilha

A planilha Excel deve conter **no mínimo** as seguintes colunas:

* `Data`
* `Hora`
* `Observação`

Colunas opcionais para análise de operadores:

* `Op Prensa`
* `Op Garra`

📌 Cada linha representa um registro horário do processo.

---

## 🧪 Exemplo de Observações

* OPERANDO
* FIM DE TURNO
* ALMOÇO
* SEM SUCATA

As observações são normalizadas automaticamente (maiúsculas e sem espaços extras).

---

## ⚙️ Instalação e Execução

### 1️⃣ Criar ambiente virtual (opcional, mas recomendado)

```bash
python -m venv venv
```

Ativar no Windows:

```bash
venv\Scripts\activate
```

---

### 2️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Executar o aplicativo

```bash
streamlit run app.py
```

O app será aberto automaticamente no navegador.

---

## 🛠️ Tecnologias

* **Python 3.10+**
* **Streamlit** – Interface e dashboard
* **Pandas** – Manipulação de dados
* **Plotly** – Gráficos interativos
* **OpenPyXL** – Leitura de arquivos Excel

---

## 🧠 Conceitos Aplicados

* Separação de responsabilidades (UI, dados, gráficos, utilidades)
* Programação modular
* Normalização de dados
* Boas práticas com Pandas
* UX aplicado a dashboards
* Pensamento analítico para dados industriais

---

## 🔮 Próximas Melhorias (Roadmap)

* Filtros globais por operador, hora e observação
* Exportação dos dados filtrados
* Geração automática de relatórios
* Deploy no Streamlit Cloud
* Testes unitários
* Autenticação de usuários

---

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)

Projeto desenvolvido por **Cleverson Passos**

📚 Estudante de Análise e Desenvolvimento de Sistemas

🎯 Foco em:

* Automação de processos
* Back-end
* Análise de dados

---

## 📄 Licença

Este projeto é de uso educacional e pode ser adaptado conforme a necessidade.

---

⭐ Se este projeto te ajudou ou serviu de inspiração, fique à vontade para utilizar, adaptar e evoluir.
