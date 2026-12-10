import pandas as pd

data = {
    'ciudad': ['cali ', ' POPAYAN', 'medellin', 'Cali', ' popayan ']
}

df = pd.DataFrame(data)

print("Original:")
print(df)

df['ciudad'] = df['ciudad'].str.strip()
df['ciudad'] = df['ciudad'].str.title()

print("Normalizadas:")
print(df)