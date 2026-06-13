import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

class Fase2:
    """
    Clase que representa y orquesta la 'Fase II: Modelado mediante Regresión Lineal'.
    
    Responsabilidades:
    - Ajustar un modelo de regresión lineal simple: Y = beta_1 * X + beta_0 + error
    - Calcular el coeficiente de determinación (R²) global del modelo.
    - Generar y guardar gráficos de diagnóstico para evaluar los supuestos del modelo (residuos).
    """
    def __init__(self, df: pd.DataFrame, dataset_name: str, x_col: str = "FSM", y_col: str = "Effort"):
        self.df = df
        self.dataset_name = dataset_name
        self.x_col = x_col
        self.y_col = y_col
        self.output_dir = os.path.join("plots", dataset_name)
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Atributos del modelo estimados tras el ajuste
        self.slope = None          # Pendiente (beta_1)
        self.intercept = None      # Intercepto (beta_0)
        self.r_value = None        # Coeficiente de correlación de Pearson
        self.p_value = None        # P-valor de significancia de la pendiente
        self.std_err = None        # Error estándar de la estimación de la pendiente
        self.r_squared = None      # Coeficiente de determinación (R²)
        self.fitted_values = None  # Valores predichos (y_sombrero)
        self.residuals = None      # Residuos o errores (y - y_sombrero)

    def ajustar_modelo(self):
        """
        Ajusta la línea recta por mínimos cuadrados utilizando scipy.stats.linregress
        y calcula los residuos de predicción.
        """
        x = self.df[self.x_col]
        y = self.df[self.y_col]
        
        # Ajustar modelo lineal simple
        self.slope, self.intercept, self.r_value, self.p_value, self.std_err = stats.linregress(x, y)
        self.r_squared = self.r_value ** 2
        
        # Calcular valores ajustados y residuales
        self.fitted_values = self.slope * x + self.intercept
        self.residuals = y - self.fitted_values

    def mostrar_resultados(self):
        """
        Imprime los parámetros clave del modelo en consola.
        """
        print(f"\n>>> Resultados Fase II: Regresión Lineal Simple ({self.dataset_name})")
        print("=" * 60)
        print(f"Ecuación estimada: Esfuerzo (Y) = {self.slope:.4f} * FSM (X) + ({self.intercept:.4f})")
        print(f"Coeficiente de Determinación (R²): {self.r_squared:.4f} ({self.r_squared * 100:.2f}% de variabilidad explicada)")
        print(f"Error Estándar de la Pendiente: {self.std_err:.4f}")
        print(f"P-Valor de la Pendiente: {self.p_value:.4e}")
        print("-" * 60)

    def generar_graficos_residuos(self):
        """
        Genera y almacena los 3 gráficos de diagnóstico de residuos:
        1. Residuos vs Ajustados: Permite evaluar la homocedasticidad (varianza constante) y linealidad.
        2. Histograma de Residuos: Permite evaluar visualmente la normalidad de los errores.
        3. Q-Q Plot: Compara los cuantiles empíricos contra los teóricos normales.
        """
        print(f"Generando y guardando graficos de residuos en '{self.output_dir}'...")
        
        # Configurar parámetros estéticos base
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.facecolor'] = '#fcfcfc'
        plt.rcParams['axes.grid'] = True
        plt.rcParams['grid.color'] = '#e2e2e2'
        plt.rcParams['grid.linestyle'] = '--'
        plt.rcParams['font.size'] = 10
        
        # 1. Gráfico de Residuos vs. Valores Ajustados
        # Hacemos una dispersión de predicción vs error. Si hay homocedasticidad, los puntos 
        # deben esparcirse aleatoriamente sin formar un "embudo" o "patrón en curva".
        plt.figure(figsize=(8, 5))
        plt.scatter(self.fitted_values, self.residuals, color='#e67e22', alpha=0.7, edgecolors='white', s=50)
        plt.axhline(y=0, color='#2c3e50', linestyle='--', linewidth=1.5) # Línea de error cero
        plt.title(f"Residuos vs. Valores Ajustados ({self.dataset_name})", fontsize=12, fontweight='bold', pad=15)
        plt.xlabel("Valores Ajustados (Predicciones)", fontsize=10)
        plt.ylabel("Residuos (Errores)", fontsize=10)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, "fase2_residuos_vs_ajustados.png"), dpi=150)
        plt.close()

        # 2. Histograma de los Residuos con Curva Normal
        # Ajustamos una distribución normal teórica (campana de Gauss) basada en la media y desviación 
        # estándar de nuestros propios residuos para ver qué tan parecidos son a la distribución teórica.
        plt.figure(figsize=(8, 5))
        plt.hist(self.residuals, bins='auto', color='#e74c3c', edgecolor='white', alpha=0.8, density=True)
        
        # Calcular y dibujar densidad normal teórica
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

        # 3. Gráfico de Probabilidad Normal Q-Q Plot
        # Si los residuos son normales, los puntos deben alinearse casi perfectamente sobre la línea recta teórica.
        plt.figure(figsize=(6, 6))
        stats.probplot(self.residuals, dist="norm", plot=plt)
        plt.title(f"Gráfico Q-Q de Residuos ({self.dataset_name})", fontsize=12, fontweight='bold', pad=15)
        plt.xlabel("Cuantiles Teóricos", fontsize=10)
        plt.ylabel("Cuantiles de los Residuos", fontsize=10)
        plt.grid(True, color='#e2e2e2', linestyle='--')
        
        # Ajustes de estilo sobre los elementos dibujados por stats.probplot
        ax = plt.gca()
        ax.get_lines()[0].set_color('#1abc9c')            # Puntos observados
        ax.get_lines()[0].set_markerfacecolor('#1abc9c')
        ax.get_lines()[0].set_markeredgecolor('white')
        ax.get_lines()[0].set_markersize(6)
        ax.get_lines()[1].set_color('#2c3e50')            # Línea de referencia y = x
        ax.get_lines()[1].set_linewidth(1.5)
        
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, "fase2_qqplot_residuos.png"), dpi=150)
        plt.close()
        
        print("OK: Graficos de residuos de Fase II guardados con exito.")
        print("=" * 60)

    def ejecutar(self):
        """
        Orquesta los métodos de la Fase II en secuencia lógica.
        """
        self.ajustar_modelo()
        self.mostrar_resultados()
        self.generar_graficos_residuos()
