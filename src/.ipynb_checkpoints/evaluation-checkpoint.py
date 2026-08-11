#Metricas
from sklearn.metrics import mean_absolute_error


#calcula o erro médio absoluto (MAE) entre o valor real e previsto
def calculate_mae(y_true, y_pred):
    return mean_absolute_error(y_true, y_pred)