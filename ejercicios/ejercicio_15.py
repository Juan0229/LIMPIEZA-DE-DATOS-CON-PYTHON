import pandas as pd
import numpy as np

data = {
    'estudiante': ['Ana', 'Luis', 'María', 'Pedro', 'Juan', 'Laura', 'Sofia'],
    'nota1': [4.5, 3.8, 4.0, 2.5, 3.0, 4.7, None],
    'nota2': [4.2, 3.5, None, 3.0, 2.8, 4.8, 4.0],
    'asistencia': [95, 70, 80, 60, 50, 98, 85]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

promedio_nota1 = df['nota1'].mean()
promedio_nota2 = df['nota2'].mean()

df['nota1'] = df['nota1'].fillna(promedio_nota1)
df['nota2'] = df['nota2'].fillna(promedio_nota2)

df['promedio_final'] = (df['nota1'] + df['nota2']) / 2

df['estado'] = 'Reprobado'
df.loc[df['promedio_final'] >= 4.0, 'estado'] = 'Aprobado'

df['rendimiento'] = 'Bajo'
df.loc[df['promedio_final'] >= 3.0, 'rendimiento'] = 'Regular'
df.loc[df['promedio_final'] >= 4.0, 'rendimiento'] = 'Bueno'
df.loc[df['promedio_final'] >= 4.5, 'rendimiento'] = 'Excelente'

print("Con rendimiento:")
print(df)

print("Resumen estadistico:")
print(df.describe())