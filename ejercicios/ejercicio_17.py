import pandas as pd
import numpy as np

data = {
    'Employee_ID': ['E001', 'E002', 'E003', 'E004', 'E005', 'E002', 'E006'],
    'Name': ['Ana García', 'Luis Martínez', None, 'Carlos López', 'María Sánchez', 'Luis Martínez', None],
    'Department': ['Sales', 'IT', 'IT', 'HR', 'Sales', 'IT', 'Finance'],
    'Salary': [45000, 52000, None, 38000, 47000, 52000, 42000],
    'Join_Date': ['2020-01-15', '2019-03-20', '2021-05-10', None, '2020-11-30', '2019-03-20', '2022-02-15'],
    'Performance_Score': [8.5, 9.0, 7.5, 8.0, 7.0, 9.0, None]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df = df.drop_duplicates(keep='first')

for depto in df['Department'].unique():
    mediana_salario = df.loc[df['Department'] == depto, 'Salary'].median()
    media_performance = df.loc[df['Department'] == depto, 'Performance_Score'].mean()
    df.loc[(df['Department'] == depto) & (df['Salary'].isnull()), 'Salary'] = mediana_salario
    df.loc[(df['Department'] == depto) & (df['Performance_Score'].isnull()), 'Performance_Score'] = media_performance

df['Name'] = df['Name'].fillna('Empleado Desconocido')

fecha_comun = df['Join_Date'].mode()[0]
df['Join_Date'] = df['Join_Date'].fillna(fecha_comun)

print("Limpio:")
print(df)