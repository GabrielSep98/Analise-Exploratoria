import pandas as pd
import matplotlib.pyplot as plt

#ler CSV

df = pd.read_csv("Trabalho/dados.csv")

#Criando a coluna receita
df["Receita"] = df["Quantidade"] * df["Preco"]

#Capturando o mes
df ["Data"] = pd.to_datetime(df["Data"])
df["Mes"]  = df["Data"].dt.to_period("M")
df["Ano"] = df["Data"].dt.to_period("Y")

#Total Vendas 

##total_vendas = df["Quantidade"].sum()

## Total de venda por mes
vendas_mes = df.groupby("Mes")["Receita"].sum()

##Produto mais vendido
produto_mais_vendido= df.groupby("Produto")["Quantidade"].sum().idxmax()

##Receita por categoria
receita_por_categoria = df.groupby("Categoria")["Receita"].sum()

##Produtos mais vendidos
vendas_produto = df.groupby("Produto")["Quantidade"].sum()

##Grafico de Barras
receita_por_categoria.plot(kind="bar", color='skyblue',title="Receita por Categoria")
plt.ylabel("Receita em R$")
plt.tight_layout() #Finalizar Layout
plt.show() #Exibir o Gragico

##Grafico de linhas
df.groupby("Mes")["Receita"].sum().plot(kind="line", color='skyblue',title="Receita Mensal")
plt.ylabel("Receita R$")
plt.xlabel("Mes")
plt.tight_layout()
plt.show()

##Grafico de Pizza
df.groupby("Categoria")["Receita"].sum().plot(kind="pie", title="Pizza")
plt.tight_layout()
plt.show()
