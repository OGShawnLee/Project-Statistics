import numpy as np
import pandas as pd
import scipy.stats as stats

class Fase3:
    """
    Clase que representa y orquesta la 'Fase III: Evaluación Estadística de Modelos'.
    
    Responsabilidades:
    - Evaluar la normalidad de los residuos mediante pruebas de hipótesis estadísticas formales.
    - Seleccionar el test estadístico adecuado para comparar el rendimiento de los modelos.
    - Dictaminar si existen diferencias estadísticamente significativas en la precisión (errores absolutos).
    """
    def __init__(self, fase2_list: list):
        self.fase2_list = fase2_list # Lista de instancias ejecutadas de la Fase 2

    def evaluar_normalidad(self, fase2_inst) -> bool:
        """
        Aplica dos pruebas de hipótesis formales de normalidad sobre los residuos de la regresión.
        Establece un nivel de significancia estandar de alpha = 0.05.
        
        Hipótesis de las pruebas:
        - H0 (Hipótesis Nula): Los residuos siguen una distribución normal.
        - H1 (Hipótesis Alternativa): Los residuos NO siguen una distribución normal.
        
        Regla de Decisión:
        - Si p-valor < 0.05: Se rechaza H0 (No Normal).
        - Si p-valor >= 0.05: No se rechaza H0 (Normal).
        """
        residuals = fase2_inst.residuals
        print(f"\n>>> Pruebas de Normalidad de Residuales: {fase2_inst.dataset_name}")
        print("=" * 60)
        
        # 1. Prueba de Shapiro-Wilk (Ideal para muestras pequeñas, pero útil como contraste general)
        stat_sw, p_sw = stats.shapiro(residuals)
        print("1. Prueba de Shapiro-Wilk:")
        print("   H0: Los residuos siguen una distribucion normal.")
        print("   H1: Los residuos NO siguen una distribucion normal.")
        print(f"   Estadistico: {stat_sw:.4f}, p-valor: {p_sw:.4e}")
        normal_sw = p_sw > 0.05
        print(f"   Resultado: {'No se rechaza H0 (Sigue una distribucion Normal)' if normal_sw else 'Se rechaza H0 (NO sigue una distribucion Normal)'}")
        
        # 2. Prueba de D'Agostino-Pearson (Basada en asimetría y curtosis de la muestra)
        stat_dp, p_dp = stats.normaltest(residuals)
        print("\n2. Prueba de D'Agostino-Pearson:")
        print("   H0: Los residuos siguen una distribucion normal.")
        print("   H1: Los residuos NO siguen una distribucion normal.")
        print(f"   Estadistico: {stat_dp:.4f}, p-valor: {p_dp:.4e}")
        normal_dp = p_dp > 0.05
        print(f"   Resultado: {'No se rechaza H0 (Sigue una distribucion Normal)' if normal_dp else 'Se rechaza H0 (NO sigue una distribucion Normal)'}")
        print("-" * 60)
        
        # Se requiere que ambas pruebas coincidan para asumir normalidad
        return normal_sw and normal_dp

    def comparar_rendimiento(self):
        """
        Selecciona y ejecuta la prueba de hipótesis adecuada para comparar los errores 
        de predicción absolutos (|y - y_sombrero|) de los modelos.
        
        Justificación de la prueba:
        - Si se cumple la normalidad: ANOVA de una vía (F-Test) o T-test para comparar medias de error.
        - Si NO se cumple la normalidad:
          Dado que los datasets (Small y Big) son INDEPENDIENTES y poseen tamaños de muestra 
          diferentes (N=45 vs N=429), no se puede aplicar un test para muestras relacionadas 
          como Friedman. En su lugar, el equivalente no paramétrico riguroso para dos muestras 
          independientes es la prueba de Mann-Whitney U.
        """
        print("\n>>> Fase III: Comparacion de Rendimiento de Modelos")
        print("=" * 60)
        
        # Evaluar normalidad para todos los modelos en la lista
        normalidad_cumplida = True
        for f2 in self.fase2_list:
            cumple = self.evaluar_normalidad(f2)
            if not cumple:
                normalidad_cumplida = False
                
        # Extraer los errores absolutos para comparar rendimiento (magnitud del error)
        errores_modelos = [np.abs(f2.residuals) for f2 in self.fase2_list]
        
        print("\nPrueba de Comparacion de Rendimiento Seleccionada:")
        if normalidad_cumplida:
            print("Supuesto de normalidad CUMPLIDO. Se aplica ANOVA de una via.")
            print("H0: Las medias de los errores absolutos son iguales entre los modelos.")
            print("H1: Al menos una de las medias de los errores absolutos es diferente.")
            stat, p_val = stats.f_oneway(*errores_modelos)
            print(f"Resultado ANOVA: Estadistico F = {stat:.4f}, p-valor = {p_val:.4e}")
            if p_val < 0.05:
                print("Se rechaza H0. Hay diferencias estadisticamente significativas en el rendimiento.")
            else:
                print("No se rechaza H0. No hay diferencias significativas en el rendimiento.")
        else:
            print("Supuesto de normalidad NO CUMPLIDO (en al menos uno de los datasets).")
            print("Dado que los conjuntos de datos son independientes y de diferente tamaño (45 vs 429),")
            print("se aplica la prueba no parametrica de Mann-Whitney U (equivalente no parametrico de dos muestras independientes).")
            print("H0: La distribucion de los errores absolutos es igual entre ambos conjuntos.")
            print("H1: La distribucion de los errores absolutos es diferente (uno tiende a tener mayores errores).")
            
            # Prueba de dos lados de Mann-Whitney U
            stat, p_val = stats.mannwhitneyu(errores_modelos[0], errores_modelos[1], alternative='two-sided')
            print(f"Resultado de Mann-Whitney U: Estadistico U = {stat:.4f}, p-valor = {p_val:.4e}")
            if p_val < 0.05:
                print("Se rechaza H0. Existen diferencias estadisticamente significativas en el rendimiento de los modelos.")
            else:
                print("No se rechaza H0. No existen diferencias estadisticamente significativas en el rendimiento.")
        
        # Presentar las métricas de rendimiento tradicionales:
        # - MAE (Mean Absolute Error): Sensible a valores extremos (outliers).
        # - MedAE (Median Absolute Error): Robusto ante valores extremos.
        print("\nResumen Descriptivo del Rendimiento (Errores Absolutos en Horas-Hombre):")
        for f2 in self.fase2_list:
            mae = np.mean(np.abs(f2.residuals))
            medae = np.median(np.abs(f2.residuals))
            print(f"- {f2.dataset_name}: MAE (Error Medio Absoluto) = {mae:.2f} hrs, MedAE (Error Mediano Absoluto) = {medae:.2f} hrs")
        print("=" * 60)
        
    def ejecutar(self):
        """
        Orquesta la evaluación estadística de la Fase III.
        """
        self.comparar_rendimiento()
