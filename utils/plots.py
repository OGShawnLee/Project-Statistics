import os
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def aplicar_estilo_fondo_claro():
    """Configura un estilo limpio y claro para los gráficos."""
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = '#fcfcfc'
    plt.rcParams['axes.grid'] = True
    plt.rcParams['grid.color'] = '#e2e2e2'
    plt.rcParams['grid.linestyle'] = '--'
    plt.rcParams['font.size'] = 10

def generar_histograma(df: pd.DataFrame, col_name: str, label: str, title: str, save_path: str):
    """Genera y guarda un histograma para la distribución de una variable."""
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 5))
    
    plt.hist(df[col_name], bins='auto', color='#3498db', edgecolor='white', alpha=0.8)
    
    plt.title(f"Distribución de {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label, fontsize=10)
    plt.ylabel("Frecuencia", fontsize=10)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()

def generar_boxplot(df: pd.DataFrame, col_name: str, label: str, title: str, save_path: str):
    """Genera y guarda un diagrama de caja para identificar valores atípicos."""
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 4))
    
    plt.boxplot(df[col_name], vert=False, patch_artist=True,
                boxprops=dict(facecolor='#2ecc71', color='#27ae60', alpha=0.8),
                capprops=dict(color='#27ae60'),
                whiskerprops=dict(color='#27ae60'),
                flierprops=dict(marker='o', markerfacecolor='#e74c3c', markeredgecolor='none', markersize=6),
                medianprops=dict(color='#ffffff', linewidth=2))
    
    plt.title(f"Valores Atípicos de {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label, fontsize=10)
    plt.gca().get_yaxis().set_visible(False)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()

def generar_grafico_dispersion(df: pd.DataFrame, col_x: str, col_y: str, label_x: str, label_y: str, title: str, save_path: str):
    """Genera y guarda un gráfico de dispersión con línea de tendencia."""
    aplicar_estilo_fondo_claro()
    plt.figure(figsize=(8, 6))
    
    x = df[col_x]
    y = df[col_y]
    
    plt.scatter(x, y, color='#9b59b6', alpha=0.7, edgecolors='white', s=50, label='Datos')
    
    # Ajuste lineal para la línea de tendencia (y = mx + c)
    coef = np.polyfit(x, y, 1)
    poly1d_fn = np.poly1d(coef)
    
    x_range = np.linspace(x.min(), x.max(), 100)
    plt.plot(x_range, poly1d_fn(x_range), color='#e74c3c', linestyle='-', linewidth=2, label='Tendencia Lineal')
    
    plt.title(f"Relación entre {title}", fontsize=12, fontweight='bold', pad=15)
    plt.xlabel(label_x, fontsize=10)
    plt.ylabel(label_y, fontsize=10)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
