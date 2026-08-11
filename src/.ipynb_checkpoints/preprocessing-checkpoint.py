#Limpeza e tranformação
import pandas as pd

#padroniza coluna de data
# cria uma função e converte a coluna date para datatime
def prepare_data(df):
    df["date"] = pd.to_datetime(df["date"])
    return df

#Soma os consumos, agrupando por data e SKU
def aggregate_daily_consumption(df):
    df_grouped = df.groupby(["date", "sku_id"])["consumption"].sum().reset_index()
    return df_grouped