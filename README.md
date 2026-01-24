# 📊 Análise de Dados Moroshima

Dashboard interativo desenvolvido em **Python + Streamlit** para análise de dados operacionais industriais, com foco em **produtividade, observações de turno e operadores (Prensa e Garra)**.

Este projeto foi estruturado com **boas práticas de engenharia de software**, separando responsabilidades em módulos e permitindo fácil manutenção, evolução e uso como **portfólio profissional**.

---

## 🚀 Funcionalidades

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

## 🗂️ Estrutura do Projeto

```
moroshima_app/
│
├── app.py                  # Arquivo principal (Streamlit UI)
│
├── data/
│   └── data_loader.py      # Leitura e limpeza de dados
│
├── charts/
│   └── charts.py           # Gráficos e visualizações
│
├── utils/
│   └── helpers.py          # Validações e funções auxiliares
│
├── requirements.txt        # Dependências do projeto
└── README.md               # Documentação
```

---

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

## 📊 Tecnologias Utilizadas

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

## 📌 Próximas Melhorias (Roadmap)

* Filtros globais por operador, hora e observação
* Exportação dos dados filtrados
* Geração automática de relatórios
* Deploy no Streamlit Cloud
* Testes unitários
* Autenticação de usuários

---

## 👨‍💻 Autor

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
