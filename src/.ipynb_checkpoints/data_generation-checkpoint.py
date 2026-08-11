#Geração do dataset
import pandas as pd
import numpy as np

np.random.seed(42) #Seta sempre o mesmo numero aleatorio

# parâmetros
dates = pd.date_range(start="2023-01-01", end="2024-12-31") #Gera o objeto 'DATES', abrangendo o seguinte intervalo de datas (Serie temporal)
skus = [f"SKU_{i}" for i in range(1, 5)] #Gera a lista ao objeto 'SKUS', formatando em string a SKU com o ID entre o intervalo informado
hospitals = [f"HOSP_{i}" for i in range(1, 3)] #Gera a lista ao objeto 'HOSP', formatando em string o HOSP com o ID entre o intervalo informado

data = [] #Criando uma lista vazia

for hospital in hospitals:
    for sku in skus:
        base_demand = np.random.randint(5, 30) #Será atribuido a variavel, um numero aleatorio sempre entre 5 e 30

        for date in dates:
            #componente de sazonalidade, no qual simula o aumento e queda de demanda 
            #(date.dayofyear, de 1 ate 665)
            #(2 * np.pi * date.dayofyear / 365) tranforma dia do ano em angulo radianos (0 → início do ano / π → meio do ano / 2π → fim do ano)
            #(np.sin, oscila -1/0/+1), que vira -10/0/-10
            seasonality = 10 * np.sin(2 * np.pi * date.dayofyear / 365) 
            noise = np.random.normal(0, 3) #gera numero aleatorio entre 0 e 3, consumo aleatorio

            consumption = max(0, int(base_demand + seasonality + noise)) #soma tudo gerando o consumo, e garante que não seja negativo

            data.append([
                date,
                sku,
                hospital,
                consumption,
                np.random.randint(5, 20),  # lead time
                np.random.randint(50, 200),  # stock
                np.random.choice(["medicamento", "opme", "material"])
            ]) #adiciona uma nova linha na lista com estas informações no decorrer do loop
            
            
            
df = pd.DataFrame(data, columns=[
    "date", "sku_id", "hospital_id", "consumption",
    "lead_time", "stock", "category"
]) #cria a tabela


df.to_csv("data/hospital_demand.csv", index=False) #exporta a tabela pro CSV