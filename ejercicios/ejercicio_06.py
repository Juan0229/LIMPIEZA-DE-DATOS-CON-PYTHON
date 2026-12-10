import pandas as pd

data = {
    'edad': ['20', '22', '19', '21'],
    'nota': ['4.5', '3.8', '4.0', '4.2']
}

df = pd.DataFrame(data)

print("Original:")
print(df)

print("Tipos antes:")
print(df.dtypes)

df['edad'] = df['edad'].astype(int)
df['nota'] = df['nota'].astype(float)

print("Despues de convertir:")
print(df)

print("Tipos despues:")
print(df.dtypes)