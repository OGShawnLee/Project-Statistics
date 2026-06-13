import os
import pandas as pd
from fases.fase1 import Fase1
from fases.fase2 import Fase2
from fases.fase3 import Fase3

# Nombre del archivo Excel con los datos y variables requeridas
FILE_NAME = "Proyecto.xlsx"
FSM_VAR_NAME = "FSM"
EFFORT_VAR_NAME = "Effort"

def main():
    """
    Función principal y punto de entrada del programa.
    Orquesta el flujo completo de análisis del proyecto:
    1. Carga del archivo Excel y detección dinámica de sus hojas de datos.
    2. Ejecución de la Fase I (AED) y Fase II (Regresión) de forma iterativa por dataset.
    3. Ejecución de la Fase III (Evaluación Estadística) comparando los datasets resultantes.
    """
    # 1. Obtener hojas disponibles en el archivo Excel
    if not os.path.exists(FILE_NAME):
        print(f"Error: No se encontró el archivo '{FILE_NAME}'. Asegúrate de que está en el mismo directorio.")
        return

    # Cargar metadatos del archivo Excel
    xls = pd.ExcelFile(FILE_NAME)
    hojas = xls.sheet_names
    print("Hojas detectadas en el archivo:", hojas)
    print("=" * 60)

    # Lista para almacenar las instancias de la Fase 2 (necesarias para comparar rendimiento en la Fase 3)
    fases_2 = []

    # 2. Procesar cada hoja de datos (Fase I y Fase II)
    for hoja in hojas:
        # Cargar los datos de la hoja en un DataFrame
        df = pd.read_excel(xls, sheet_name=hoja)
        
        # Validar que existan las variables del modelo
        if FSM_VAR_NAME not in df.columns or EFFORT_VAR_NAME not in df.columns:
            print(f"Advertencia: La hoja '{hoja}' no contiene las columnas '{FSM_VAR_NAME}' y/o '{EFFORT_VAR_NAME}'. Omitiendo...")
            continue
            
        print(f"\n>>> INICIANDO PROCESAMIENTO DATASET: {hoja} <<<")
        print("=" * 60)
        
        # Ejecutar Fase I: Análisis Exploratorio de Datos (AED) y gráficos base
        fase1 = Fase1(df, dataset_name=hoja, x_col=FSM_VAR_NAME, y_col=EFFORT_VAR_NAME)
        fase1.ejecutar()
        
        # Ejecutar Fase II: Modelado mediante Regresión Lineal y gráficos de residuos
        fase2 = Fase2(df, dataset_name=hoja, x_col=FSM_VAR_NAME, y_col=EFFORT_VAR_NAME)
        fase2.ejecutar()
        
        # Almacenar la instancia del modelo para la comparación posterior
        fases_2.append(fase2)

    # 3. Ejecutar Fase III: Evaluación Estadística Comparativa de los Modelos
    if len(fases_2) >= 2:
        fase3 = Fase3(fases_2)
        fase3.ejecutar()
    else:
        print("\nAdvertencia: Se requieren al menos 2 conjuntos de datos para la comparacion de la Fase III.")

if __name__ == "__main__":
    main()