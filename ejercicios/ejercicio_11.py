import pandas as pd

data = {
    'cliente': ['A', 'B', 'C', 'D', 'E', 'F'],
    'total_compras': [120000, 450000, 800000, 250000, 600000, 300000]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['segmento'] = 'Bronce'
df.loc[df['total_compras'] >= 200000, 'segmento'] = 'Plata'
df.loc[df['total_compras'] >= 400000, 'segmento'] = 'Oro'
df.loc[df['total_compras'] >= 700000, 'segmento'] = 'Premium'

print("Con segmento:")
print(df)