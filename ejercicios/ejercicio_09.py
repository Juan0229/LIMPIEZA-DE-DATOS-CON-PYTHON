import pandas as pd

data = {
    'nombre': ['Ana', 'Luis', 'María', 'Pedro', 'Juan', 'Laura'],
    'nota': [4.8, 3.9, 4.2, 2.7, 3.5, 4.0],
    'asistencia': [95, 60, 85, 70, 50, 90]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['estado_academico'] = 'Bajo'
df.loc[(df['nota'] >= 3.0), 'estado_academico'] = 'Regular'
df.loc[(df['nota'] >= 4.0) & (df['asistencia'] >= 80), 'estado_academico'] = 'Bueno'
df.loc[(df['nota'] >= 4.5) & (df['asistencia'] >= 90), 'estado_academico'] = 'Excelente'

print("Con estado academico:")
print(df)