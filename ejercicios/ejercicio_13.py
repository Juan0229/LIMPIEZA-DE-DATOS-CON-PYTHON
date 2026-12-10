import pandas as pd

data = {
    'cliente': ['Ana', 'Luis', 'María', 'Pedro', 'Juan'],
    'ingreso': [3000000, 1800000, 4500000, 1200000, 2500000],
    'deuda': [500000, 1500000, 1000000, 900000, 400000]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['ratio_deuda'] = df['deuda'] / df['ingreso']
df['riesgo'] = 'Alto'
df.loc[df['ratio_deuda'] < 0.2, 'riesgo'] = 'Bajo'
df.loc[(df['ratio_deuda'] >= 0.2) & (df['ratio_deuda'] <= 0.5), 'riesgo'] = 'Medio'

print("Con riesgo financiero:")
print(df)