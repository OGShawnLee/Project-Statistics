import os
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def aplicar_estilo_fondo_claro():
    """
    Configura un estilo gráfico limpio, claro y legible para Matplotlib,
    cumpliendo con el requerimiento de alta legibilidad y fondo claro.
    Establece la cuadrícula (grid), colores neutros de fondo y tamaños de fuentes.
    """
    plt.rcParams['figure.facecolor'] = 'white'      # Fondo blanco de la figura entera
    plt.rcParams['axes.facecolor'] = '#fcfcfc'        # Fondo gris claro del área de dibujo
    plt.rcParams['axes.grid'] = True                  # Mostrar cuadrícula por defecto
    plt.rcParams['grid.color'] = '#e2e2e2'            # Color sutil de la cuadrícula
    plt.rcParams['grid.linestyle'] = '--'             # Línea discontinua para no saturar visualmente
    plt.rcParams['font.size'] = 10                     # Tamaño base de las fuentes

def generar_histograma(df: pd.DataFrame, col_name: str, label: str, title: str, save_path: str):
    """
    Genera y guarda un histograma de frecuencias.
    Permite examinar la distribución y la forma (simetría/asimetría) de una variable continua.
    
    Parámetros:
    -----------
    df : pd.DataFrame
        El conjunto de datos.
    col_name : str
        Nombre de la variable.
    label : str
        Etiqueta del eje X (p. ej., "Tamaño Funcional (NESMA)").
    title : str
        Título de la variable (p. ej., "FSM (Small - 45)").
    save_path : str
        Ruta del archivo de imagen resultante.
    """
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 5))
    
    # Se utiliza bins='auto' para que Matplotlib elija el número óptimo de intervalos
    # (por ejemplo, basándose en la regla de Freedman-Diaconis para evitar sesgos visuales).
    plt.hist(df[col_name], bins='auto', color='#3498db', edgecolor='white', alpha=0.8)
    
    plt.title(f"Distribución de {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label, fontsize=10)
    plt.ylabel("Frecuencia", fontsize=10)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()

def generar_boxplot(df: pd.DataFrame, col_name: str, label: str, title: str, save_path: str):
    """
    Genera y guarda un diagrama de caja y bigotes (boxplot) de forma horizontal.
    Es de gran utilidad para detectar gráficamente la asimetría de los datos,
    los rangos de dispersión (Rango Intercuartílico IQR) y posibles valores atípicos (outliers).
    """
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 4))
    
    # Se configura patch_artist=True para poder pintar el interior de la caja.
    # Los outliers (fliers) se definen con círculos rojos ('o') para resaltarlos.
    plt.boxplot(df[col_name], vert=False, patch_artist=True,
                boxprops=dict(facecolor='#2ecc71', color='#27ae60', alpha=0.8),
                capprops=dict(color='#27ae60'),
                whiskerprops=dict(color='#27ae60'),
                flierprops=dict(marker='o', markerfacecolor='#e74c3c', markeredgecolor='none', markersize=6),
                medianprops=dict(color='#ffffff', linewidth=2))
    
    plt.title(f"Valores Atípicos de {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label, fontsize=10)
    plt.gca().get_yaxis().set_visible(False) # Quita marcas del eje Y ya que es 1D
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()

def generar_grafico_dispersion(df: pd.DataFrame, col_x: str, col_y: str, label_x: str, label_y: str, title: str, save_path: str):
    """
    Genera y guarda un gráfico de dispersión (scatter plot) con una línea de tendencia lineal.
    Permite observar visualmente la relación conjunta y dirección del tamaño funcional (X) vs el esfuerzo (Y).
    """
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 6))
    
    x = df[col_x]
    y = df[col_y]
    
    # Dibujar los datos observados en el plano bidimensional
    plt.scatter(x, y, color='#9b59b6', alpha=0.7, edgecolors='white', s=50, label='Datos')
    
    # Ajustar un polinomio de grado 1 (recta: y = mx + c) usando mínimos cuadrados ordinarios
    coef = np.polyfit(x, y, 1)
    poly1d_fn = np.poly1d(coef)
    
    # Dibujar la línea de tendencia a lo largo del dominio de los datos
    x_range = np.linspace(x.min(), x.max(), 100)
    plt.plot(x_range, poly1d_fn(x_range), color='#e74c3c', linestyle='-', linewidth=2, label='Tendencia Lineal')
    
    plt.title(f"Relación entre {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label_x, fontsize=10)
    plt.ylabel(label_y, fontsize=10)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
