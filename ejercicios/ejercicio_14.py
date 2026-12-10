import pandas as pd
import numpy as np

data = {
    'id': [1, 2, 3, 3, 4, 5, 6],
    'nombre': ['Ana', 'Luis', None, 'María', 'Pedro', 'Juan', 'Laura'],
    'edad': [20, 22, None, 19, 150, -3, 21],
    'nota': [4.5, 3.8, None, 4.0, None, 2.5, 4.7],
    'ciudad': ['cali ', 'POPAYAN', None, 'Cali ', ' popayan', 'medellin', 'CALI']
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

print("Final:")
print(df)