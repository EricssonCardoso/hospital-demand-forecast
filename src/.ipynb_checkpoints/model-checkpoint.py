#Treinamento do modelo
from prophet import Prophet

#ajusta nome das colunas da tabela para serem o grafico
def prepare_prophet_format(df, sku):
    df_sku = df[df["sku_id"] == sku][["date", "consumption"]]
    df_sku = df_sku.rename(columns={
        "date": "ds",
        "consumption": "y"
    })
    return df_sku


#cria função para treinar modelo
def train_prophet(df):
    #modelo inteligente(tendencia,sazonalidade,feriado)
    model = Prophet()
    #aplica o treinamento
    model.fit(df)
    return model

#pega o modelo treinado e gera previsões para o futuro
def make_forecast(model, periods=90):
    future = model.make_future_dataframe(periods=periods) #cria datas futuras, 90 dias
    forecast = model.predict(future) #faz a previsão
    return forecast