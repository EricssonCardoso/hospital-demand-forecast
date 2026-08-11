# 📦 Hospital Demand Forecasting System

Sistema inteligente de previsão de demanda para insumos hospitalares, desenvolvido para apoiar decisões estratégicas de reposição, reduzir rupturas e otimizar níveis de estoque.

---

## 🎯 Visão Geral

Este projeto simula um cenário real de gestão de suprimentos hospitalares, aplicando técnicas de ciência de dados para prever o consumo futuro de materiais.

A solução integra:
- Modelagem preditiva  
- Análise de séries temporais  
- Visualização interativa  

---

## 🧠 Problema de Negócio

A gestão de estoque hospitalar enfrenta desafios críticos:

- 🚨 Ruptura de itens essenciais (impacto direto na segurança do paciente)  
- 📦 Excesso de estoque (custos elevados e risco de vencimento)  
- 📉 Baixa previsibilidade da demanda  

Esses problemas resultam em decisões reativas e ineficientes.

---

## 💡 Solução Proposta

Desenvolvimento de um sistema preditivo capaz de:

- Antecipar padrões de consumo  
- Identificar sazonalidades  
- Apoiar decisões de compra baseadas em dados  
- Reduzir incertezas operacionais  

A solução inclui um dashboard interativo para simulação de cenários.

---

## 🏗️ Arquitetura da Solução
Data Layer → Preprocessing → Forecast Model → Evaluation → Application Layer

- **Data Layer**: dataset simulado com comportamento realista  
- **Preprocessing**: tratamento e agregação dos dados  
- **Model**: previsão com Prophet  
- **Evaluation**: validação com MAE  
- **Application**: interface com Streamlit  

---

## 🛠️ Stack Tecnológico

- Python  
- Pandas / NumPy  
- Prophet (forecasting)  
- Scikit-learn (métricas)  
- Matplotlib  
- Streamlit  

---

## 📊 Metodologia

### 1. Geração de Dados
Simulação de consumo hospitalar com:
- Componente base  
- Sazonalidade (função senoidal)  
- Ruído aleatório  

---

### 2. Pré-processamento
- Conversão de datas  
- Agregação por SKU  
- Preparação para séries temporais  

---

### 3. Modelagem
Utilização do Prophet para capturar:
- Tendência  
- Sazonalidade  
- Padrões recorrentes  

---

### 4. Avaliação

Métrica utilizada:

- **MAE (Mean Absolute Error)** → erro médio absoluto entre valores reais e previstos  

---

## 📈 Resultados e Insights

- O modelo identificou **padrões sazonais consistentes** no consumo  
- Boa aderência entre previsão e dados históricos  
- Aumento da incerteza conforme o horizonte de previsão (comportamento esperado)  

💡 **Insight chave:**
> A presença de sazonalidade indica a necessidade de planejamento antecipado de compras para evitar rupturas em períodos de pico.

---

## 🖥️ Aplicação Interativa

O sistema permite:

- Seleção de SKU  
- Visualização do histórico de consumo  
- Geração de previsões futuras  
- Interpretação de tendência e incerteza  

---

## 📷 Demonstração

*(adicione aqui o print do seu Streamlit)*

---

## 📁 Estrutura do Projeto
hospital-demand-forecast/
│
├── data/ # dataset
├── notebooks/ # análise exploratória
├── src/ # lógica de negócio
├── app/ # aplicação Streamlit
├── requirements.txt
└── README.md

---

## ▶️ Como Executar

### 1. Clonar o repositório
git clone <seu-repo>
cd hospital-demand-forecast

### 2. Instalar dependências
pip install -r requirements.txt

### 3. Executar aplicação
python -m streamlit run app/streamlit_app.py

---

## 🚀 Roadmap (Evoluções Futuras)
 - 📦 Simulação de estoque (dias de cobertura)
 - ⚠️ Alertas de ruptura
 - 🧠 Otimização de pedidos (MRP)
 - 🔗 Integração com dados reais
 - 📊 Dashboard executivo com KPIs

---

## 🧠 Diferenciais do Projeto
 - Aplicação em contexto real (Supply Chain hospitalar)
 - Integração ponta a ponta (dados → modelo → aplicação)
 - Foco em tomada de decisão
 - Estrutura modular (nível produção)

---

## 👨‍💻 Autor

Ericsson Cardoso
📊 Data Science | Supply Chain Analytics