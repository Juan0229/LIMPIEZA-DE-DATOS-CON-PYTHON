import pandas as pd
import numpy as np

data = {
    'id': [1, 2, 3, 3, 4, 5],
    'nombre': ['Ana', 'Luis', None, 'María', 'Pedro', 'Juan'],
    'edad': [20, None, 150, 19, 21, 200],
    'nota': [4.5, 3.8, None, 4.0, None, 2.5],
    'ciudad': ['cali ', 'POPAYAN', None, 'Cali ', ' popayan', 'Medellin']
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df = df.drop_duplicates()
mediana_edad = df['edad'].median()
promedio_nota = df['nota'].mean()

df['edad'] = df['edad'].fillna(mediana_edad)
df['nota'] = df['nota'].fillna(promedio_nota)
df['ciudad'] = df['ciudad'].fillna('Desconocida')

df.loc[(df['edad'] < 0) | (df['edad'] > 100), 'edad'] = mediana_edad

df['ciudad'] = df['ciudad'].str.strip().str.title()

df['estado'] = 'Reprobado'
df.loc[df['nota'] >= 4.0, 'estado'] = 'Aprobado'

print("Limpio:")
print(df)