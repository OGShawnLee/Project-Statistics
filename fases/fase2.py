import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

class Fase2:
    def __init__(self, df: pd.DataFrame, dataset_name: str, x_col: str = "FSM", y_col: str = "Effort"):
        self.df = df
        self.dataset_name = dataset_name
        self.x_col = x_col
        self.y_col = y_col
        self.output_dir = os.path.join("plots", dataset_name)
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Atributos del modelo
        self.slope = None
        self.intercept = None
        self.r_value = None
        self.p_value = None
        self.std_err = None
        self.r_squared = None
        self.fitted_values = None
        self.residuals = None

    def ajustar_modelo(self):
        x = self.df[self.x_col]
        y = self.df[self.y_col]
        
        # Ajuste de regresión lineal simple
        self.slope, self.intercept, self.r_value, self.p_value, self.std_err = stats.linregress(x, y)
        self.r_squared = self.r_value ** 2
        
        # Valores predichos (ajustados) y residuos (Y_real - Y_pred)
        self.fitted_values = self.slope * x + self.intercept
        self.residuals = y - self.fitted_values

    def mostrar_resultados(self):
        print(f"\n>>> Resultados Fase II: Regresión Lineal Simple ({self.dataset_name})")
        print("=" * 60)
        print(f"Ecuación estimada: Esfuerzo (Y) = {self.slope:.4f} * FSM (X) + ({self.intercept:.4f})")
        print(f"Coeficiente de Determinación (R²): {self.r_squared:.4f} ({self.r_squared * 100:.2f}% de variabilidad explicada)")
        print(f"Error Estándar de la Pendiente: {self.std_err:.4f}")
        print(f"P-Valor de la Pendiente: {self.p_value:.4e}")
        print("-" * 60)

    def generar_graficos_residuos(self):
        print(f"Generando y guardando graficos de residuos en '{self.output_dir}'...")
        
        # Estilo claro
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.facecolor'] = '#fcfcfc'
        plt.rcParams['axes.grid'] = True
        plt.rcParams['grid.color'] = '#e2e2e2'
        plt.rcParams['grid.linestyle'] = '--'
        plt.rcParams['font.size'] = 10
        
        # 1. Gráfico de Residuos vs. Valores Ajustados
        plt.figure(figsize=(8, 5))
        plt.scatter(self.fitted_values, self.residuals, color='#e67e22', alpha=0.7, edgecolors='white', s=50)
        plt.axhline(y=0, color='#2c3e50', linestyle='--', linewidth=1.5)
        plt.title(f"Residuos vs. Valores Ajustados ({self.dataset_name})", fontsize=12, fontweight='bold', pad=15)
        plt.xlabel("Valores Ajustados (Predicciones)", fontsize=10)
        plt.ylabel("Residuos (Errores)", fontsize=10)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, "fase2_residuos_vs_ajustados.png"), dpi=150)
        plt.close()

        # 2. Histograma de los Residuos
        plt.figure(figsize=(8, 5))
        plt.hist(self.residuals, bins='auto', color='#e74c3c', edgecolor='white', alpha=0.8, density=True)
        # Dibujar la campana de Gauss teórica
        mu, std = self.residuals.mean(), self.residuals.std()
        xmin, xmax = plt.xlim()
        x_axis = np.linspace(xmin, xmax, 100)
        plt.plot(x_axis, stats.norm.pdf(x_axis, mu, std), color='#2c3e50', linewidth=2, label='Normal Teórica')
        plt.title(f"Distribución de Residuos ({self.dataset_name})", fontsize=12, fontweight='bold', pad=15)
        plt.xlabel("Residuos", fontsize=10)
        plt.ylabel("Densidad de Frecuencia", fontsize=10)
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, "fase2_histograma_residuos.png"), dpi=150)
        plt.close()

        # 3. Gráfico Q-Q (Probabilidad Normal)
        plt.figure(figsize=(6, 6))
        stats.probplot(self.residuals, dist="norm", plot=plt)
        plt.title(f"Gráfico Q-Q de Residuos ({self.dataset_name})", fontsize=12, fontweight='bold', pad=15)
        plt.xlabel("Cuantiles Teóricos", fontsize=10)
        plt.ylabel("Cuantiles de los Residuos", fontsize=10)
        plt.grid(True, color='#e2e2e2', linestyle='--')
        
        # Ajustes estéticos del Q-Q Plot
        ax = plt.gca()
        ax.get_lines()[0].set_color('#1abc9c')  # Puntos
        ax.get_lines()[0].set_markerfacecolor('#1abc9c')
        ax.get_lines()[0].set_markeredgecolor('white')
        ax.get_lines()[0].set_markersize(6)
        ax.get_lines()[1].set_color('#2c3e50')  # Línea de regresión Q-Q
        ax.get_lines()[1].set_linewidth(1.5)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, "fase2_qqplot_residuos.png"), dpi=150)
        plt.close()
        
        print("OK: Graficos de residuos de Fase II guardados con exito.")
        print("=" * 60)

    def ejecutar(self):
        self.ajustar_modelo()
        self.mostrar_resultados()
        self.generar_graficos_residuos()
