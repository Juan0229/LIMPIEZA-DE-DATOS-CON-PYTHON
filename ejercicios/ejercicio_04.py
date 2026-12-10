import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'María', 'Pedro', 'Juan'],
    'edad': [20, 22, 150, 19, 200]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

print("Edades mayores a 100:")
print(df[df['edad'] > 100])

mediana_edad = df['edad'].median()
print("Mediana de edad:", mediana_edad)

df.loc[df['edad'] > 100, 'edad'] = mediana_edad
print("Despues de corregir:")
print(df)