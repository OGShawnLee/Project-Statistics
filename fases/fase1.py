import os
import pandas as pd
from utils.stats import calcular_estadisticos_descriptivos, calcular_correlacion
from utils.plots import generar_histograma, generar_boxplot, generar_grafico_dispersion

class Fase1:
    def __init__(self, df: pd.DataFrame, dataset_name: str, x_col: str = "FSM", y_col: str = "Effort"):
        self.df = df
        self.dataset_name = dataset_name
        self.x_col = x_col
        self.y_col = y_col
        self.output_dir = os.path.join("plots", dataset_name)
        os.makedirs(self.output_dir, exist_ok=True)

    def calcular_analisis_descriptivo(self):
        fsm_stats = calcular_estadisticos_descriptivos(self.df, self.x_col)
        effort_stats = calcular_estadisticos_descriptivos(self.df, self.y_col)
        
        # Combinar en un único DataFrame para una presentación tabular limpia
        tabla_resumen = pd.DataFrame({
            f"FSM ({self.x_col})": fsm_stats,
            f"Esfuerzo ({self.y_col})": effort_stats
        })
        
        print("\nTABLA RESUMEN - ESTADISTICOS DESCRIPTIVOS:")
        print(tabla_resumen.to_string())
        print("-" * 60)

    def calcular_correlacion(self):
        r_pearson = calcular_correlacion(self.df, self.x_col, self.y_col)
        print(f"Coeficiente de correlacion de Pearson (r): {r_pearson:.4f}")
        
        # Interpretación preliminar de la correlación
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
        print(f"Generando y guardando graficos de Fase I en '{self.output_dir}'...")
        
        # Histogramas
        generar_histograma(
            self.df, self.x_col, "Tamaño Funcional (NESMA)", f"FSM ({self.dataset_name})", 
            os.path.join(self.output_dir, "histograma_fsm.png")
        )
        generar_histograma(
            self.df, self.y_col, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({self.dataset_name})", 
            os.path.join(self.output_dir, "histograma_esfuerzo.png")
        )
        
        # Boxplots
        generar_boxplot(
            self.df, self.x_col, "Tamaño Funcional (NESMA)", f"FSM ({self.dataset_name})", 
            os.path.join(self.output_dir, "boxplot_fsm.png")
        )
        generar_boxplot(
            self.df, self.y_col, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({self.dataset_name})", 
            os.path.join(self.output_dir, "boxplot_esfuerzo.png")
        )
        
        # Scatter Plot con Línea de Tendencia
        generar_grafico_dispersion(
            self.df, self.x_col, self.y_col, "Tamaño Funcional (NESMA)", "Esfuerzo (Horas-Hombre)", 
            f"FSM vs Esfuerzo ({self.dataset_name})", os.path.join(self.output_dir, "dispersion_tendencia.png")
        )
        print("OK: Graficos de Fase I guardados con exito.")
        print("=" * 60)

    def ejecutar(self):
        self.calcular_analisis_descriptivo()
        self.calcular_correlacion()
        self.generar_graficos()
