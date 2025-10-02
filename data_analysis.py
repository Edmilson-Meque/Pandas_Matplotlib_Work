import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Carregar os dados
df = pd.read_csv("sample_data.csv")  # substitua pelo seu arquivo

# 2️⃣ Explorar os dados
print("Primeiras linhas:")
print(df.head())

print("\nInformações gerais:")
print(df.info())

print("\nResumo estatístico:")
print(df.describe())

print("\nContagem de valores ausentes:")
print(df.isnull().sum())

# 3️⃣ Análise simples
# Exemplo: média de uma coluna numérica
if "Price" in df.columns:
    print("\nMédia da coluna Price:", df["Price"].mean())

# 4️⃣ Visualizações
# Histograma de uma coluna numérica
if "Price" in df.columns:
    plt.hist(df["Price"].dropna(), bins=10, color='skyblue', edgecolor='black')
    plt.title("Distribuição de Price")
    plt.xlabel("Price")
    plt.ylabel("Frequência")
    plt.show()

# Gráfico de barras de uma coluna categórica
if "Category" in df.columns:
    df["Category"].value_counts().plot(kind='bar', color='orange')
    plt.title("Contagem por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Contagem")
    plt.show()
