# Databricks notebook source
# MAGIC %md
# MAGIC # Práctica EDA en Databricks
# MAGIC
# MAGIC En esta práctica se realiza un análisis exploratorio de datos usando el dataset tips de Seaborn.  Puesto que no cuento con un csv propio y al tratar de utilizar uno de internet databricks no me deja por el formato de serverless en el que estoy trabajando.

# COMMAND ----------

# MAGIC %md
# MAGIC # Ejercicio #1

# COMMAND ----------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import importlib.metadata as metadata

sns.set(style="whitegrid")

df = sns.load_dataset("tips")
print(df.head())

print("\n  Tipos de datos ")
print(df.info())

print("\n Variables cuantitativas ")
print(df.describe())

print("\n Variables cualitativas ")
print(df.select_dtypes(include=["object", "category"]).describe())

print("\n Frecuencia de variables cualitativas ")
for col in ['sex', 'smoker', 'day', 'time']:
    print(f"\nColumna: {col}")
    print(df[col].value_counts())

# COMMAND ----------

# MAGIC %md
# MAGIC ### ¿Cómo se relaciona este análisis con las metodologías vistas en clase (DLM, DL,CRISP-DM)?
# MAGIC
# MAGIC El dataset contiene variables cuantitativas como total_bill, tip y size.
# MAGIC También contiene variables cualitativas como sex, smoker, day y time.
# MAGIC
# MAGIC
# MAGIC Relación con metodologías:
# MAGIC Se relaciona peusto que, el EDA corresponde a la etapa de comprensión de datos en CRISP-DM.
# MAGIC Permite preparar y validar los datos antes de modelar.

# COMMAND ----------

# MAGIC %md
# MAGIC # Ejercicio #2
# MAGIC

# COMMAND ----------


# Scatter
plt.figure()
sns.scatterplot(data=df, x="total_bill", y="tip")
plt.title("Relación entre cuenta total y propina")
plt.show()

# Bar plot
plt.figure()
sns.countplot(data=df, x="day")
plt.title("Cantidad de observaciones por día")
plt.show()

# Histograma
plt.figure()
sns.histplot(data=df, x="total_bill", bins=20, kde=True)
plt.title("Distribución de la cuenta total")
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ###  ¿Cómo se podría identificar el tipo de gráfico ideal para presentar información de un dataset?
# MAGIC La elección del gráfico depende del tipo de variables y del objetivo del análisis.
# MAGIC
# MAGIC Si se desea analizar la relación entre dos variables numéricas, se utiliza un gráfico de dispersión "scatter plot".  
# MAGIC Si se busca comparar categorías, es más adecuado un gráfico de barras "bar plot".  
# MAGIC Para analizar la distribución de una variable numérica, se utiliza un histograma.  
# MAGIC
# MAGIC En general, la selección del gráfico se basa en si las variables son cuantitativas o cualitativas, y en el tipo de análisis que se desea realizar, como comparación, distribución o relación entre datos.

# COMMAND ----------

# MAGIC %md
# MAGIC # Ejercicio #3

# COMMAND ----------

for col in ["total_bill", "tip", "size"]:
    print(f"\nAnálisis de {col}")
    print(df[col].describe())
    
    plt.figure()
    sns.histplot(df[col], bins=20, kde=True)
    plt.title(f"Histograma de {col}")
    plt.show()

# Scatter con categoría
sns.scatterplot(data=df, x="total_bill", y="tip", hue="smoker")
plt.title("Cuenta vs propina (fumador/no fumador)")
plt.show()

# Cualitativas
for col in ["sex", "smoker", "day", "time"]:
    sns.countplot(data=df, x=col)
    plt.title(f"Distribución de {col}")
    plt.show()

# Pie
df["day"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Proporción por día")
plt.ylabel("")
plt.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ### ¿Tendría sentido incluir un Análisis Exploratorio de Datos en un pipeline de datos?
# MAGIC
# MAGIC Sí. Incluir un EDA en un pipeline de datos ayuda a revisar la calidad de la información antes de usarla en análisis o modelos.  
# MAGIC Permite detectar valores nulos, errores, outliers, cambios en distribuciones y problemas en las variables.  
# MAGIC Además, sirve como una etapa de validación para asegurar que los datos sean consistentes y útiles antes de continuar con el procesamiento o modelado.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Ejercicio #4
# MAGIC

# COMMAND ----------

# MAGIC %sh
# MAGIC pip show seaborn

# COMMAND ----------

import importlib.metadata as metadata

print("Versión de seaborn:", metadata.version("seaborn"))
print("Versión de pandas:", metadata.version("pandas"))

print("\nMetadata del dataset:")
print("Shape:", df.shape)
print("Columnas:", df.columns)
print("Tipos:\n", df.dtypes)


# COMMAND ----------

# MAGIC %md
# MAGIC ### ¿Cómo beneficiaría un buen manejo de metadata a un pipeline de datos?
# MAGIC
# MAGIC Un buen manejo de metadata permite entender mejor el origen, la estructura y las características de los datos dentro de un pipeline.  
# MAGIC Esto facilita la trazabilidad, ya que se puede identificar de dónde provienen los datos y cómo han sido transformados.
# MAGIC
# MAGIC Además, mejora la calidad del pipeline al permitir detectar errores, inconsistencias o cambios en los datos de forma temprana.  
# MAGIC También contribuye a la reproducibilidad, ya que otros usuarios pueden comprender y replicar los procesos realizados.
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Ejercicio #5

# COMMAND ----------

# MAGIC %md
# MAGIC ## Repositorio de GitHub
# MAGIC
# MAGIC https://github.com/jimenaestradad/intro_a_datos_proyectos
# MAGIC
# MAGIC ## Página de Portafolio (GitHub Pages)
# MAGIC
# MAGIC https://jimenaestradad.github.io/intro_a_datos_proyectos/

# COMMAND ----------

# MAGIC %md
# MAGIC ### ¿Cuál sería el archivo ideal para mostrar los proyectos en una página de Portafolio?
# MAGIC
# MAGIC El archivo ideal es index.html, ya que es el archivo principal que utilizan los navegadores y plataformas como GitHub Pages para mostrar el contenido de una página web.  
# MAGIC
# MAGIC Este archivo permite estructurar y presentar los proyectos de forma visual utilizando HTML, CSS y, si se desea, JavaScript.  
# MAGIC