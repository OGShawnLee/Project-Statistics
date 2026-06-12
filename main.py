import os
import pandas as pd
from utils.stats import calcular_estadisticos_descriptivos, calcular_correlacion
from utils.plots import generar_histograma, generar_boxplot, generar_grafico_dispersion

FILE_NAME = "Proyecto.xlsx"
FSM_VAR_NAME = "FSM"
EFFORT_VAR_NAME = "Effort"

def main():
    if not os.path.exists(FILE_NAME):
        print(f"Error: No se encontró el archivo '{FILE_NAME}'. Asegúrate de que está en el mismo directorio.")
        return

    xls = pd.ExcelFile(FILE_NAME)
    hojas = xls.sheet_names
    print("Hojas detectadas en el archivo:", hojas)
    print("=" * 60)

    os.makedirs("plots", exist_ok=True)

    for hoja in hojas:
        print(f"\n>>> Procesando Dataset: {hoja}")
        print("=" * 60)
        
        df = pd.read_excel(xls, sheet_name=hoja)
        
        if FSM_VAR_NAME not in df.columns or EFFORT_VAR_NAME not in df.columns:
            print(f"Advertencia: La hoja '{hoja}' no contiene las columnas '{FSM_VAR_NAME}' y/o '{EFFORT_VAR_NAME}'. Omitiendo...")
            continue
            
        fsm_stats = calcular_estadisticos_descriptivos(df, FSM_VAR_NAME)
        effort_stats = calcular_estadisticos_descriptivos(df, EFFORT_VAR_NAME)
        
        tabla_resumen = pd.DataFrame({
            f"FSM ({FSM_VAR_NAME})": fsm_stats,
            f"Esfuerzo ({EFFORT_VAR_NAME})": effort_stats
        })
        
        print("\nTABLA RESUMEN - ESTADISTICOS DESCRIPTIVOS:")
        print(tabla_resumen.to_string())
        print("-" * 60)

        r_pearson = calcular_correlacion(df, FSM_VAR_NAME, EFFORT_VAR_NAME)
        print(f"Coeficiente de correlacion de Pearson (r): {r_pearson:.4f}")
        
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

        nombre_directorio = hoja
        path_plots_hoja = os.path.join("plots", nombre_directorio)
        os.makedirs(path_plots_hoja, exist_ok=True)
        
        print(f"Generando y guardando graficos en '{path_plots_hoja}'...")
        
        # Histogramas
        generar_histograma(
            df, FSM_VAR_NAME, "Tamaño Funcional (NESMA)", f"FSM ({hoja})", 
            os.path.join(path_plots_hoja, "histograma_fsm.png")
        )
        generar_histograma(
            df, EFFORT_VAR_NAME, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({hoja})", 
            os.path.join(path_plots_hoja, "histograma_esfuerzo.png")
        )
        
        # Boxplots
        generar_boxplot(
            df, FSM_VAR_NAME, "Tamaño Funcional (NESMA)", f"FSM ({hoja})", 
            os.path.join(path_plots_hoja, "boxplot_fsm.png")
        )
        generar_boxplot(
            df, EFFORT_VAR_NAME, "Esfuerzo de Desarrollo (Horas-Hombre)", f"Esfuerzo ({hoja})", 
            os.path.join(path_plots_hoja, "boxplot_esfuerzo.png")
        )
        
        # Scatter Plot con Línea de Tendencia
        generar_grafico_dispersion(
            df, FSM_VAR_NAME, EFFORT_VAR_NAME, "Tamaño Funcional (NESMA)", "Esfuerzo (Horas-Hombre)", 
            f"FSM vs Esfuerzo ({hoja})", os.path.join(path_plots_hoja, "dispersion_tendencia.png")
        )
        
        print("OK: Graficos guardados con exito.")
        print("=" * 60)

if __name__ == "__main__":
    main()