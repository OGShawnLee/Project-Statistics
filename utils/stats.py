import pandas as pd

def calcular_estadisticos_descriptivos(df: pd.DataFrame, var_name: str) -> pd.Series:
    series = df[var_name]
    return pd.Series({
        'Media': series.mean(),
        'Mediana': series.median(),
        'Desviación Estándar': series.std(),
        'Mínimo': series.min(),
        'Máximo': series.max(),
        'Q1 (25%)': series.quantile(0.25),
        'Q3 (75%)': series.quantile(0.75)
    })

def calcular_correlacion(df: pd.DataFrame, var_x: str, var_y: str) -> float:
    return float(df[var_x].corr(df[var_y]))
