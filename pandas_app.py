import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("gastos.csv", encoding="utf-8")

resultado = (
    df.groupby("Categoria")["Valor"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
categorias = resultado["Categoria"]
valores = resultado["Valor"]

plt.bar(categorias, valores)

plt.title("Gastos por categoria")
plt.xlabel("Categoria")
plt.ylabel("Valor (R$)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("grafico.png")
plt.show()