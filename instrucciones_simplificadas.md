# Proyecto Final: Estimación de Esfuerzo de Software
*Técnicas de Modelado Predictivo y Evaluación Estadística (NESMA vs. Esfuerzo)*

Este documento contiene las instrucciones simplificadas para el desarrollo y entrega del proyecto final de estadística.

---

## 📌 Información General
* **Modalidad:** Individual.
* **Datos:** Cada estudiante trabaja con **dos conjuntos de datos independientes**.
* **Variables en cada conjunto:**
  * **Variable Independiente ($X$):** Tamaño funcional (puntos de función NESMA).
  * **Variable Dependiente ($Y$):** Esfuerzo de desarrollo (horas-hombre).

---

## 🚀 Fases del Proyecto

### Fase I: Análisis Exploratorio de Datos (AED)
El objetivo es entender la estructura y distribución de los datos antes de modelar.
1. **Tabla de estadísticas descriptivas** para $X$ e $Y$:
   * Media, mediana, desviación estándar, mínimos, máximos y cuartiles.
2. **Visualización gráfica** (ejes etiquetados, fondos claros):
   * **Histogramas:** Para examinar la distribución de cada variable.
   * **Diagramas de caja (Boxplots):** Para identificar valores atípicos (*outliers*).
   * **Gráficos de dispersión (Scatter plots):** Relación entre NESMA ($X$) y Esfuerzo ($Y$), incluyendo línea de tendencia.
3. **Correlación:** Calcular el coeficiente de correlación lineal e interpretar si el comportamiento observado sugiere una relación lineal o no lineal.

### Fase II: Modelado mediante Regresión Lineal
Establecer el modelo de comparación base.
1. **Ajuste del modelo:** Regresión lineal simple explicando el Esfuerzo en función del tamaño NESMA.
2. **Resultados del modelo:**
   * Ecuación matemática estimada.
   * Coeficiente de Determinación ($R^2$).
3. **Análisis residual:** Generar gráficos de residuos para identificar visualmente patrones, heterocedasticidad o desviaciones graves de la normalidad.

### Fase III: Evaluación Estadística de Modelos
Evaluación rigurosa de los errores de predicción.
1. **Pruebas de normalidad:** Aplicar al menos **dos pruebas estadísticas** a los residuales.
   * Para cada prueba, documentar: Hipótesis Nula ($H_0$), Hipótesis Alternativa ($H_1$), Estadístico de prueba, p-valor e interpretación.
2. **Comparación de rendimiento:** Seleccionar el método adecuado según los resultados de normalidad:
   * **Si se cumple la normalidad:** Aplicar Análisis de Varianza (ANOVA).
   * **Si NO se cumple la normalidad:** Aplicar prueba no paramétrica de Friedman (o alternativa equivalente).
3. **Interpretación:** Dictaminar de forma estadística si hay diferencias significativas de rendimiento entre conjuntos de datos/modelos y cuál es el mejor.

### Fase IV: Análisis Crítico e Interpretación
Redactar un análisis técnico respondiendo a:
* ¿Los modelos tienden a **sobreestimar** o **subestimar** el esfuerzo? ¿Bajo qué condiciones?
* ¿Hay patrones sistemáticos en los errores que violen supuestos de regresión?
* **Complejidad vs. Precisión:** ¿Justifican los modelos complejos su uso frente a la simplicidad de la regresión lineal?

### Fase V: Conclusiones
* Reflexión crítica integrada que unifique el análisis exploratorio, modelado matemático y pruebas estadísticas.

---

## 📁 Lineamientos y Formato de Entrega

### A. Formato General
* **Reporte Final:** Formato **PDF** únicamente.
* **Código:** Adjuntar archivo de código limpio y comentado (script de R, Jupyter Notebook o link a Google Colab/repositorio).
* **Gráficos:** Generar obligatoriamente con **fondo blanco o neutro** para asegurar legibilidad.

### B. Estructura del Reporte PDF
1. **Portada:** Título, nombre del estudiante, asignatura y fecha.
2. **Introducción:** Contextualización del esfuerzo de software y método NESMA.
3. **Desarrollo Metodológico:** Fases I a V bien identificadas.
4. **Presentación de Resultados:**
   * Tablas con títulos en la **parte superior**.
   * Figuras/gráficos con pie de foto explicativo en la **parte inferior**.
   * Justificación formal (p-valores) para cada decisión estadística tomada.
5. **Referencias:** Opcional.

---

## 🛠️ Criterios de Evaluación
* Precisión en fórmulas, pruebas de hipótesis y terminología.
* Profundidad en la interpretación de los datos y gráficas (no solo mostrar la gráfica, sino explicar su significado).
* Redacción limpia, sin faltas de ortografía y con secuencia lógica.
