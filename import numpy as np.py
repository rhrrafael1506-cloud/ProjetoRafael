import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import csv


df = pd.read_csv(r"C:/Users/Aluno/Downloads/dados_agro.csv", sep=',', encoding='utf-8')
print(df.head())
print("*" *60)


alertas = df[df['bomba_ligada'].isin(['Sim'])]
alertas.head()




#Contar quantos alertas/críticos cada máquina teve
alertas_por_maquina = alertas['umidade (%)'].mean()
print(alertas_por_maquina)




#Média
media_umidade = df['umidade (%)'].mean()    
print(f"Média da Umidade (%): {media_umidade:.2f}\n")
print("*" *30)


#variância
df['temperatura (°C)'].var()
print("Variância:", df['temperatura (°C)'].var(),'\n')
print("*" *30)


sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
df.corr(numeric_only=True).unstack().sort_values(ascending=False)
plt.show()