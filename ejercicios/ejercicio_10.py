import pandas as pd
import numpy as np

data = {
    'cliente': ['Ana', 'Luis', None, 'Pedro', 'Pedro', 'Juan'],
    'edad': [25, None, 30, 150, 45, -5],
    'compras': [200000, 150000, None, 300000, 300000, 100000],
    'ciudad': ['cali ', 'POPAYAN', None, 'Cali', ' cali ', 'medellin']
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df = df.drop_duplicates()

mediana_edad = df['edad'].median()
promedio_compras = df['compras'].mean()

df['edad'] = df['edad'].fillna(mediana_edad)
df['compras'] = df['compras'].fillna(promedio_compras)
df['ciudad'] = df['ciudad'].fillna('Desconocida')

df.loc[(df['edad'] < 0) | (df['edad'] > 100), 'edad'] = mediana_edad

df['ciudad'] = df['ciudad'].str.strip().str.title()

print("Limpio:")
print(df)