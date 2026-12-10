import pandas as pd
import numpy as np

data = {
    'ID': [1, 2, 3, 4],
    'Nombre': [' juan ', 'ANNA', 'Luis', 'Marta'],
    'Edad': [25, np.nan, -5, 30],
    'Ciudad': ['Madrid', 'Bogotá', 'México', None]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['Nombre'] = df['Nombre'].str.strip()
print("Sin espacios:")
print(df)

df['Nombre'] = df['Nombre'].str.title()
print("Formato titulo:")
print(df)

media_edad = df['Edad'].mean()
df['Edad'] = df['Edad'].fillna(media_edad)
print("Edad con promedio:")
print(df)

df['Ciudad'] = df['Ciudad'].fillna('Desconocido')
print("Ciudad con Desconocido:")
print(df)

df.loc[df['Edad'] < 0, 'Edad'] = media_edad
print("Edades corregidas:")
print(df)