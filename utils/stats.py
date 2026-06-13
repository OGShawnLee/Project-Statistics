import pandas as pd

def calcular_estadisticos_descriptivos(df: pd.DataFrame, var_name: str) -> pd.Series:
    """
    Calcula medidas de tendencia central y dispersión para una variable cuantitativa.
    
    Parámetros:
    -----------
    df : pd.DataFrame
        DataFrame de Pandas que contiene los datos.
    var_name : str
        Nombre de la columna (variable) a analizar.
        
    Retorna:
    --------
    pd.Series
        Serie con los estadísticos calculados:
        - Media aritmética (promedio central)
        - Mediana (percentil 50, valor central posicional)
        - Desviación estándar muestral (medida de dispersión estándar)
        - Valor mínimo y máximo
        - Cuartil 1 (Q1, percentil 25) y Cuartil 3 (Q3, percentil 75)
    """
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
    """
    Calcula el coeficiente de correlación de Pearson entre dos variables continuas.
    
    El coeficiente 'r' de Pearson mide la fuerza y dirección de la relación lineal 
    entre dos variables cuantitativas. Toma valores en el rango [-1, 1]:
    - r = 1: Relación lineal positiva perfecta.
    - r = -1: Relación lineal negativa perfecta.
    - r = 0: Ausencia de relación lineal.
    """
    return float(df[var_x].corr(df[var_y]))
