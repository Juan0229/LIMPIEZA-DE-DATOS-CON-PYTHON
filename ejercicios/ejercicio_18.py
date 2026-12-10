import pandas as pd

def eliminar_acentos(texto):
    reemplazos = {
        'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u',
        'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U',
        'ñ': 'n', 'Ñ': 'N'
    }
    for acento, sin_acento in reemplazos.items():
        texto = texto.replace(acento, sin_acento)
    return texto

data = {
    'Product_ID': ['P001', 'P002', 'P003', 'P004', 'P005', 'P006'],
    'Product_Name': ['laptop gaming', 'MOUSE INALAMBRICO', 'Teclado Mecánico', 'monitor 4k', 'AURICULARES GAMER', 'silla ergonómica'],
    'Category': ['Electrónica', 'Accesorio', 'Electrónica', 'electrónica', 'accesorio', 'Mobiliario'],
    'Price_USD': [1200.50, 45.99, 89.99, 350.00, 129.99, 299.99],
    'Weight_g': [2500, 150, 800, 5500, 350, 12500],
    'Stock': [15, 120, 45, 28, 67, 12],
    'Rating': ['4.5/5', '3.8/5', '4.2/5', '4.7/5', '4.0/5', '4.9/5']
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['Product_Name'] = df['Product_Name'].str.strip().str.capitalize()
df['Category'] = df['Category'].apply(eliminar_acentos).str.capitalize()

tasa_cambio = 0.92
df['Price_EUR'] = (df['Price_USD'] * tasa_cambio).round(2)

df['Weight_kg'] = (df['Weight_g'] / 1000).round(3)

df['Rating'] = df['Rating'].str.split('/').str[0].astype(float)

df['Stock_Status'] = 'Bajo'
df.loc[(df['Stock'] >= 20) & (df['Stock'] <= 50), 'Stock_Status'] = 'Medio'
df.loc[df['Stock'] > 50, 'Stock_Status'] = 'Alto'

print("Final:")
print(df)