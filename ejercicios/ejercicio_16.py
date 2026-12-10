import pandas as pd

data = {
    'Order_ID': [101, 102, 103, 104, 105, 106, 107],
    'Customer Name': ['Juan Pérez', 'María López', None, 'Carlos Ruiz', 'Ana Gómez', 'Luis Fernández', 'María López'],
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Tablet', 'Laptop', 'mouse'],
    'Price': ['$1,200.50', '25.99', '45.00', '350', '550.75', '$1,200.50', '25.99'],
    'Quantity': [1, 2, 1, 1, 1, 1, 2],
    'Order Date': ['2023-01-15', '2023-01-15', '2023-01-16', '15/01/2023', '2023-01-17', '2023-01-15', '2023-01-15'],
    'City': ['Madrid', 'Barcelona', 'barcelona', 'VALENCIA', 'Sevilla', 'Madrid', 'Barcelona']
}

df = pd.DataFrame(data)

print("Primeras tres filas:")
print(df.head(3))

print("Valores nulos por columna:")
print(df.isnull().sum())

print("Duplicados exactos:")
print(df[df.duplicated()])

print("Valores unicos en Product:", df['Product'].nunique())
print("Valores unicos en City:", df['City'].nunique())

print("Informacion general:")
df.info()