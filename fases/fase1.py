import os
import pandas as pd
from utils.stats import calcular_estadisticos_descriptivos, calcular_correlacion
from utils.plots import generar_histograma, generar_boxplot, generar_grafico_dispersion

class Fase1:
    """
    Clase que representa y orquesta la 'Fase I: Análisis Exploratorio de Datos (AED)' del proyecto.
    
    Responsabilidades:
    - Calcular estadísticas de tendencia central y dispersión de las variables.
    - Calcular el coeficiente de correlación lineal de Pearson.
    - Generar y almacenar los gráficos exploratorios (histogramas, boxplots, diagramas de dispersión).
    """
    def __init__(self, df: pd.DataFrame, dataset_name: str, x_col: str = "FSM", y_col: str = "Effort"):
        self.df = df
        self.dataset_name = dataset_name
        self.x_col = x_col
        self.y_col = y_col
        # Ruta de guardado para los gráficos asociados a este dataset
        self.output_dir = os.path.join("plots", dataset_name)
        os.makedirs(self.output_dir, exist_ok=True)

    def calcular_analisis_descriptivo(self):
        """
        Calcula estadísticas para ambas variables y las imprime en forma de tabla resumen.
        """
        fsm_stats = calcular_estadisticos_descriptivos(self.df, self.x_col)
        effort_stats = calcular_estadisticos_descriptivos(self.df, self.y_col)
        
        # Combinar en un único DataFrame de Pandas para su visualización en consola
        tabla_resumen = pd.DataFrame({
            f"FSM ({self.x_col})": fsm_stats,
            f"Esfuerzo ({self.y_col})": effort_stats
        })
        
        print("\nTABLA RESUMEN - ESTADISTICOS DESCRIPTIVOS:")
        print(tabla_resumen.to_string())
        print("-" * 60)

    def calcular_correlacion(self):
        """
        Calcula e imprime el coeficiente de correlación de Pearson con una interpretación textual preliminar.
        """
        r_pearson = calcular_correlacion(self.df, self.x_col, self.y_col)
        print(f"Coeficiente de correlacion de Pearson (r): {r_pearson:.4f}")
        
        # Regla empírica general de interpretación de la fuerza lineal
        interpretacion_corr = ""
        if abs(r_pearson) >= 0.7:
            interpretacion_corr = "Fuerte"
        elif abs(r_pearson) >= 0.4:
            interpretacion_corr = "Moderada"
        else:
            interpretacion_corr = "Debil"
        
        direccion_corr = "positiva" if r_pearson > 0 else "negativa"
        print(f"   Interpretacion preliminar: Relacion lineal {direccion_corr} de fuerza {interpretacion_corr}.")
        print("-" * 60)

    def generar_graficos(self):
        """
        Genera y guarda los 5 gráficos descriptivos solicitados en la Fase I.
        """
        print(f"Generando y guardando graficos de Fase I en '{self.output_dir}'...")
        
        # 1. Histogramas
        generar_histograma(
            self.df, self.x_col, "Tamaño Funcional (NESMA)", f"FSM ({self.dataset_name})", 
            os.path.join(self.output_dir, "histograma_fsm.png")
        )
        generar_histograma(
            self.df, self.y_col, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({self.dataset_name})", 
            os.path.join(self.output_dir, "histograma_esfuerzo.png")
        )
        
        # 2. Boxplots para análisis de outliers
        generar_boxplot(
            self.df, self.x_col, "Tamaño Funcional (NESMA)", f"FSM ({self.dataset_name})", 
            os.path.join(self.output_dir, "boxplot_fsm.png")
        )
        generar_boxplot(
            self.df, self.y_col, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({self.dataset_name})", 
            os.path.join(self.output_dir, "boxplot_esfuerzo.png")
        )
        
        # 3. Gráfico de dispersión X-Y con recta ajustada
        generar_grafico_dispersion(
            self.df, self.x_col, self.y_col, "Tamaño Funcional (NESMA)", "Esfuerzo (Horas-Hombre)", 
            f"FSM vs Esfuerzo ({self.dataset_name})", os.path.join(self.output_dir, "dispersion_tendencia.png")
        )
        print("OK: Graficos de Fase I guardados con exito.")
        print("=" * 60)

    def ejecutar(self):
        """
        Orquesta los métodos de la Fase I en secuencia lógica.
        """
        self.calcular_analisis_descriptivo()
        self.calcular_correlacion()
        self.generar_graficos()
