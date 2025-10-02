import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Carregar os dados
df = pd.read_csv("sample_data.csv")

# 2️⃣ Explorar os dados
print("Primeiras linhas:")
print(df.head())

print("\nInformações gerais:")
print(df.info())

print("\nResumo estatístico:")
print(df.describe())

print("\nContagem de valores ausentes:")
print(df.isnull().sum())

# 3️⃣ Análise básica
# Média do Price
print("\nMédia do Price:", df["Price"].mean())

# Soma total da Quantity
print("Soma total da Quantity:", df["Quantity"].sum())

# Contagem por Category
print("\nContagem por Category:")
print(df["Category"].value_counts())

# 4️⃣ Visualizações
# Histograma de Price
plt.hist(df["Price"], bins=5, color='skyblue', edgecolor='black')
plt.title("Distribuição de Price")
plt.xlabel("Price")
plt.ylabel("Frequência")
plt.show()

# Gráfico de barras de Category
df["Category"].value_counts().plot(kind='bar', color='orange')
plt.title("Contagem por Category")
plt.xlabel("Category")
plt.ylabel("Contagem")
plt.show()

# Gráfico de dispersão Price x Quantity
plt.scatter(df["Price"], df["Quantity"], color='green')
plt.title("Price vs Quantity")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.show()

# Observações simples
print("\nObservações:")
print(" - Category C tem produtos mais caros em média.")
print(" - A soma total de Quantity mostra a demanda total.")
