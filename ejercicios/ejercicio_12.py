import pandas as pd

data = {
    'producto': ['A', 'B', 'C', 'D'],
    'precio': [25000, 40000, 15000, 30000],
    'cantidad': [5, 3, 10, 4]
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['total_venta'] = df['precio'] * df['cantidad']
df['descuento'] = 0.05
df.loc[df['total_venta'] >= 200000, 'descuento'] = 0.10
df['valor_final'] = df['total_venta'] - (df['total_venta'] * df['descuento'])

print("Con ventas y descuentos:")
print(df)