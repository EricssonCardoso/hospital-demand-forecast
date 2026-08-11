import sys
import os
sys.path.append(os.path.abspath(".."))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.preprocessing import prepare_data, aggregate_daily_consumption
from src.model import prepare_prophet_format, train_prophet, make_forecast

# título
st.title("📦 Previsão de Demanda Hospitalar")

# carregar dados
df = pd.read_csv("data/hospital_demand.csv")
df = prepare_data(df)
df_grouped = aggregate_daily_consumption(df)

# selecionar SKU
sku = st.selectbox("Selecione o SKU", df_grouped["sku_id"].unique())

# preparar dados
df_sku = prepare_prophet_format(df_grouped, sku)

# treinar modelo
model = train_prophet(df_sku)

# previsão
forecast = make_forecast(model, periods=90)

# gráfico
fig = model.plot(forecast)
st.pyplot(fig)