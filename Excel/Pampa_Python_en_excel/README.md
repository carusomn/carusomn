# 📂 Estructura y Contenido del Libro de Trabajo (`Pampa.xlsx`)

Este documento detalla la arquitectura, el propósito y el contenido analítico de cada una de las 5 hojas que integran el archivo de cálculo utilizado para el Análisis Exploratorio de Datos (EDA) del activo **Pampa Energía (PAM)**.

La información fue extraida de: [data912](https://data912.com/)

---

## 1. 📊 Data
* **Propósito:** Funcionar como el *dataset* o repositorio central de datos brutos del proyecto.
* **Volumen de datos:** Contiene un registro histórico diario continuo con un total de **1,092 observaciones** (días hábiles de mercado), abarcando desde enero de 2022 hasta mayo de 2026.
* **Estructura de Columnas:**
  * `date`: Variable temporal con la fecha exacta de la rueda comercial (`datetime64`).
  * `year`: Año de la observación (extracción matemática para segmentación anual).
  * `month`: Mes de la observación (extracción matemática para análisis estacional).
  * `Open price`: Precio de apertura del activo en el mercado doméstico (`float64`).
  * `Max price`: Precio máximo intradía alcanzado por la acción (`float64`).
  * `Low price`: Precio mínimo intradía registrado (`float64`).
  * `Close price`: Precio oficial de cierre de la jornada bursátil (`float64`).
  * `Notional trading volume`: Volumen nominal bruto de acciones negociadas en el día (`int64`).

---

## 2. 📈 Tabla Resumen
* **Propósito:** Consolidar y presentar formalmente la matriz de indicadores descriptivos calculados globalmente sobre el activo bursátil.
* **Contenido Estadístico:** Desglosa métricas estadísticas clave organizadas en columnas para cada variable de precio (`Open`, `High`, `Low`, `Close`) y volumen comercializado (`Volume`):
  * **Métricas de Tendencia Central:** Media aritmética y Mediana.
  * **Métricas de Dispersión Absoluta y Relativa:** Desviación Estándar, Varianza y Coeficiente de Variación porcentual (C.V. %).
  * **Límites de Distribución:** Valores Mínimos, Máximos y el Rango dinámico del periodo.
  * **Métricas de Forma:** Coeficiente de Asimetría (para evaluar sesgos hacia las colas) y Curtosis (para cuantificar la concentración de datos en torno a la media y la presencia de *outliers*).
  * **Indicadores de Posición:** Percentiles de control clave de la serie de tiempo (como P5 y P25).

![Tabla_Resumen](TablaResumen.jpg)

---

## 3. 🛠️ Calculos Individuales
* **Propósito:** Servir como bitácora de auditoría interna, preparación y validación secuencial del set de datos (*Data Wrangling*).
* **Contenido Analítico:** Documenta de forma lineal el flujo de procesos lógicos de analítica, tales como:
  * El aislamiento metodológico de variables exclusivamente numéricas de interés, descartando marcas temporales no requeridas para el modelado formal.
  * La inspección visual del formato de la matriz mediante el comando estadístico `.head()`.
  * La validación de los esquemas estructurales e integridad de tipo de campo (`.dtypes`), confirmando la correcta asimilación de variables numéricas continuas frente a discretas.

---

## 4. 🐍 Analisis
* **Propósito:** Espacio avanzado de desarrollo analítico e integración directa de código enfocado en automatización estadística.
* **Componentes Tecnológicos:** Destaca por implementar celdas analíticas con la nueva tecnología de integración **Python en Excel (`=PY...`)**. 
* **Flujo del Proceso:** Almacena scripts funcionales específicos que:
  * Capturan dinámicamente las propiedades de las cabeceras directamente desde la hoja nativa de origen (`Data`).
  * Realizan segmentaciones o rebanados (*slicing*) matriciales automáticos.
  * Ejecutan la función algorítmica `.describe()` de la biblioteca `pandas` para auditar la consistencia matemática en tiempo real del modelo financiero.

---

## 5. 🖼️ Graficos
*  **Propósito:** Actuar como el lienzo visual y contenedor estético del proyecto.
*  **Contenido Visual:** Centraliza las representaciones gráficas del comportamiento del activo generadas a través de las librerías científicas de visualización en Python (`matplotlib` y `seaborn`). Incluye los gráficos interpretativos de las series temporales de precios, diagramas de caja bursátiles (*boxplots*), histogramas de distribución de frecuencias y curvas de volumen negociado que sustentan las conclusiones del EDA.

![Pampa](image.png)




> **Nota:** Este análisis es estrictamente académico e informativo y no representa de ninguna manera una recomendación de inversión o asesoramiento financiero.