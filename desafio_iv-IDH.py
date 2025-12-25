import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


tabela = pd.read_excel(r"C:\Users\bbpim\OneDrive\Desktop\DataSci\Desafio_Pratico_IV.xlsx")
print(tabela.head(5))

#Qual é a média do PIB per capita das cidades com IDH abaixo de 0.75? Compare com as cidades com IDH 
# acima ou igual a 0.75. Utilize também uma variável demográfica dentro do conjunto de dados estudado 
# que seja capaz, em teoria, de explicar um PIB per capita menor para cidades com IDH abaixo de 0,75.
media = tabela[tabela["IDH"] < 0.75]["PIB_per_capita"].mean() 
print(f"Média do PIB per capita das cidades com IDH abaixo de 0.75 é: {media:.2f}")
print("-"*35)
print("Cidades com IDH acima ou igual a 0.75:")
print(tabela.loc[tabela["IDH"] >= 0.75, ["Municipio", "IDH","PIB_per_capita"]]) #pegar linhas e essas colunas, seguindo uma condição
print("-"*35)
media_desemprego = tabela["TaxaDesemprego"].mean()
media_pib = tabela["PIB_per_capita"].mean()
print(f"A média da taxa de desemprego é: {media_desemprego:.2f}")
print(f"A média do PIB per capita é: {media_pib:.2f}")
media_idh = tabela["IDH"].mean()
print(f"A média do IDH é: {media_idh:.2f}")
print("Cidades com taxa de desemprego acima da média:")
print(tabela.loc[
    (tabela["TaxaDesemprego"] >= media_desemprego) &
    (tabela["IDH"] < 0.75), 
    ["Municipio", "IDH","PIB_per_capita","TaxaDesemprego"]
    ].sort_values(by="TaxaDesemprego", ascending=True))


#Existe uma diferença significativa na Taxa de Desemprego entre cidades com IDH abaixo de 0.75 e 
#cidades com IDH igual ou acima de 0.75?
desemprego_menor075 = tabela[tabela["IDH"] < 0.75]["TaxaDesemprego"].mean()
desemprego_maior075 = tabela[tabela["IDH"] >= 0.75]["TaxaDesemprego"].mean() 
print(f"A média de desemprego nas cidades com IDH abaixo de 0.75 é {desemprego_menor075:.2f} e maior ou igual 0.75 é {desemprego_maior075:.2f} ")

#Qual é a relação entre desigualdade (Índice de Gini) e PIB per capita? Utilize o gráfico mais apropriado.
plt.scatter(tabela["Gini"],tabela["PIB_per_capita"], color="blue")
plt.xlabel("Gini")
plt.ylabel("PIB per capita")
#plt.show()

#Quais são os 3 municípios mais desiguais?
print("Os 3 municípios mais desiguais:")
print(tabela[["Municipio","PIB_per_capita","TaxaDesemprego", "Gini"]]
      .sort_values(by="Gini", ascending=False).head(3))

#Mostre os municipios com os piores indices
print("-"*35)
print(f"O menor PIB per capita:")
print(tabela.loc[tabela["PIB_per_capita"].idxmin(),["Municipio", "PIB_per_capita"]])
print("-"*35)
print(f"O menor IDH:")
print(tabela.loc[tabela["IDH"].idxmin(),["Municipio", "IDH"]])
print("-"*35)
print(f"A pior taxa de desemprego:")
print(tabela.loc[tabela["TaxaDesemprego"].idxmax(),["Municipio", "TaxaDesemprego"]])
print("-"*35)
print(f"A maior taxa de desigualdade:")
print(tabela.loc[tabela["Gini"].idxmax(),["Municipio", "Gini"]])

print("-"*35)
print("-"*35)
#Mostre os 3 municipios com os melhores indices
print("Os top 3 municipios com os melhores indicadores:")
print("Os 3 municípios menos desiguais:")
print(tabela[["Municipio", "Gini"]]
      .sort_values(by="Gini", ascending=True).head(3))
print("-"*35)
print("Os 3 municípios com maior IDH:")
print(tabela[["Municipio","IDH"]]
      .sort_values(by="IDH", ascending=False).head(3))
print("-"*35)
print("Os 3 municípios com menor taxa de desemprego:")
print(tabela[["Municipio","TaxaDesemprego"]]
      .sort_values(by="TaxaDesemprego", ascending=True).head(3))
print("-"*35)
print("Os 3 municípios com maior PIB per capita:")
print(tabela[["Municipio","PIB_per_capita"]]
      .sort_values(by="PIB_per_capita", ascending=False).head(3))
