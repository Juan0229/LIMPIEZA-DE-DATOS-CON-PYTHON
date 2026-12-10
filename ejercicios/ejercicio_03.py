import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'María', 'Pedro', 'Juan'],
    'edad': [20, None, 19, 21, None],
    'nota': [4.5, 3.8, None, 4.2, 2.5]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

mediana_edad = df['edad'].median()
promedio_nota = df['nota'].mean()

df['edad'] = df['edad'].fillna(mediana_edad)
df['nota'] = df['nota'].fillna(promedio_nota)

print("Edad con mediana:", mediana_edad)
print("Nota con promedio:", promedio_nota)
print(df)