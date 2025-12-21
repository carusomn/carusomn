# Proyecto Airbnb 2019 🏢

Este proyecto es un **análisis exploratorio de datos (EDA)** realizado en Python a partir de un dataset de airbnb Market trends 2019.

## 📌 Objetivo
El objetivo es aplicar técnicas de manipulación y visualización de datos para responder preguntas concretas sobre las tendencias de mercado de Airbnb en el año 2019 para la ciudad de New york.

## 📂 Contenido del repositorio
- `Airbnb2019.ipynb`: Notebook de Jupyter con el análisis paso a paso.
- Archivos datasets en formato .xlsx, .csv y .tsv

## 🔧 Requisitos
Para correr el notebook se necesitan las siguientes librerías de Python:

```bash
pip install pandas matplotlib seaborn notebook
```

## 📊 Análisis realizado
1. Importación de los 3 tipos de archivos.
2. Unimos los 3 archivos para generar un solo dataframe con pd.merge().
3. Conversion a tipo datetime con pd.to_datetime() para utilizar min() y max().
4. Utilizamos str.lower() y str.replace() para trabajar en columnas de textos y números.
5. Utilizamos str.split() para generar dos nuevas columnas (Distrito y Barrio).
6. Generamos un reporte por distrito y barrio con Groupby.
7. Generamos visualizaciones con: sns.boxplot() y sns.barplot()





---

✍️ Autor: **Mauro Nicolás Caruso**  
📅 Año: 2025
