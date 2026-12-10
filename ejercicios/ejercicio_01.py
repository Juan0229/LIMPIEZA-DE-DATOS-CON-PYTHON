import pandas as pd

data = {
    'nombre': ['Ana', None, 'María', 'Pedro'],
    'edad': [20, 22, None, 21],
    'nota': [4.5, 3.8, None, 4.2]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

print("Valores nulos por columna:")
print(df.isnull())

print("Conteo de faltantes:")
print(df.isnull().sum())

print("Total de faltantes:", df.isnull().sum().sum())