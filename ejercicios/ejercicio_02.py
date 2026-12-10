import pandas as pd

data = {
    'id': [1, 2, 3, 3, 4, 5, 5],
    'nombre': ['Ana', 'Luis', 'María', 'María', 'Pedro', 'Juan', 'Juan'],
    'edad': [20, 22, 19, 19, 21, 23, 23]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

print("Registros duplicados:")
print(df.duplicated())

print("Cantidad de duplicados:", df.duplicated().sum())

df_sin_duplicados = df.drop_duplicates()
print("Sin duplicados:")
print(df_sin_duplicados)