import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'María', 'Pedro'],
    'nota': [4.5, 3.8, 4.0, 2.9]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['estado'] = 'Reprobado'
df.loc[df['nota'] >= 4.0, 'estado'] = 'Aprobado'

print("Con columna estado:")
print(df)