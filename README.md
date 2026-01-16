# 📊 Business Case Health Score Dashboard

Dashboard interativo desenvolvido em **Python + Streamlit** para avaliação da **saúde de um negócio**, combinando **KPIs financeiros**, **qualidade de dados** e **geração automática de relatórios**.

O projeto simula um cenário real de análise de dados empresarial, focando não apenas em métricas, mas também na **confiabilidade do dataset**, algo crítico em ambientes corporativos.

https://github.com/user-attachments/assets/6eb595ce-1ad4-4c44-a400-1384eb9a7978

---

## 🚀 Funcionalidades

### 📈 KPIs de Negócio
- Receita total
- Ticket médio
- Crescimento mensal de receita
- Visualização gráfica de tendência

### 🧪 Análise de Qualidade de Dados (Health Score)
- Percentual de valores nulos por coluna
- Datas inválidas e datas futuras
- Detecção de outliers
- Cálculo de **score de qualidade (0–100)** com penalidades automáticas
- Interpretação automática do resultado

### 📊 Visualização
- Visualização tabular dos dados
- Estatísticas avançadas do dataset (linhas, colunas, tipos)
- Gráficos interativos via Streamlit

### 📄 Exportação de Relatórios
- Relatório em **JSON**
- Relatório executivo em **PDF**
  - KPIs
  - Score de qualidade
  - Estrutura clara para tomada de decisão

### 🧪 Testes Unitários
- Testes para KPIs
- Testes para análise de qualidade de dados
- Cobertura de código com `pytest-cov`

---

## 🛠️ Tecnologias Utilizadas

- Python 3.10+
- Streamlit
- Pandas
- Pytest
- ReportLab (PDF)
- JSON

---

## ▶️ Como Executar o Projeto

### 1️⃣ Clone o repositório
```
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

## 2️⃣ Crie e ative um ambiente virtual
```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

## 3️⃣ Instale as dependências
```
pip install -r requirements.txt
```

## 4️⃣ Execute o aplicativo
```
streamlit run src/app.py
```

## 🧪 Executando os Testes
```
pytest --cov=src
```

### 🎯 Objetivo do Projeto

Este projeto foi criado com foco em:

- Simular problemas reais de dados empresariais
- Aplicar boas práticas de análise de dados
- Demonstrar organização de código e testes
- Unir análise, engenharia e comunicação de resultados

### 📌 Próximos Passos (Evoluções Possíveis)

- Integração com banco de dados (PostgreSQL)
- Deploy em cloud
- Autenticação de usuários
- Monitoramento de métricas em tempo real
