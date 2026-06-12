import os
import pandas as pd
from fases.fase1 import Fase1
from fases.fase2 import Fase2

FILE_NAME = "Proyecto.xlsx"
FSM_VAR_NAME = "FSM"
EFFORT_VAR_NAME = "Effort"

def main():
    # 1. Obtener hojas disponibles en el archivo Excel
    if not os.path.exists(FILE_NAME):
        print(f"Error: No se encontró el archivo '{FILE_NAME}'. Asegúrate de que está en el mismo directorio.")
        return

    xls = pd.ExcelFile(FILE_NAME)
    hojas = xls.sheet_names
    print("Hojas detectadas en el archivo:", hojas)
    print("=" * 60)

    # 2. Procesar cada hoja de datos (Fase I y Fase II)
    for hoja in hojas:
        # Cargar datos de la hoja
        df = pd.read_excel(xls, sheet_name=hoja)
        
        # Validar variables requeridas
        if FSM_VAR_NAME not in df.columns or EFFORT_VAR_NAME not in df.columns:
            print(f"Advertencia: La hoja '{hoja}' no contiene las columnas '{FSM_VAR_NAME}' y/o '{EFFORT_VAR_NAME}'. Omitiendo...")
            continue
            
        print(f"\n>>> INICIANDO PROCESAMIENTO DATASET: {hoja} <<<")
        print("=" * 60)
        
        # Ejecutar Fase I: Análisis Exploratorio de Datos (AED)
        fase1 = Fase1(df, dataset_name=hoja, x_col=FSM_VAR_NAME, y_col=EFFORT_VAR_NAME)
        fase1.ejecutar()
        
        # Ejecutar Fase II: Modelado mediante Regresión Lineal
        fase2 = Fase2(df, dataset_name=hoja, x_col=FSM_VAR_NAME, y_col=EFFORT_VAR_NAME)
        fase2.ejecutar()

if __name__ == "__main__":
    main()