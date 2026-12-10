# PROYECTO ADSO – LIMPIEZA Y ANALISIS DE DATOS CON PYTHON

## Nombre del proyecto
LimpiezaDatos_ADSO

## Objetivo
Desarrollar una aplicación de consola en Python que permita ejecutar y comprobar diferentes ejercicios de limpieza y transformación de datos utilizando Pandas y NumPy. El proyecto está dirigido a estudiantes principiantes del programa Tecnologo en Analisis y Desarrollo de Software (ADSO) del SENA.

## Tecnologías utilizadas
- Python 3.15.2
- Pandas 3.1.2 (manipulacion y analisis de datos)
- NumPy 2.5.5 (operaciones matematicas y valores nulos)

## Requisitos
- Python instalado en la computadora
- Conexión a internet para instalar las librerías (solo la primera vez)

## Instalación

### Paso 1: Crear la carpeta del proyecto
La carpeta del proyecto se encuentra en:
```
C:\LimpiezaDatos_ADSO
```

### Paso 2: Crear y activar el entorno virtual
Abrir una terminal (PowerShell o CMD) y ejecutar:

```
python -m venv venv
```

Para activar el entorno virtual en PowerShell:
```
C:\LimpiezaDatos_ADSO\venv\Scripts\Activate.ps1
```

Para activar el entorno virtual en CMD:
```
C:\LimpiezaDatos_ADSO\venv\Scripts\activate.bat
```

Cuando el entorno está activo, se muestra `(venv)` al inicio de la línea de comandos.

Para desactivar el entorno virtual:
```
deactivate
```

### Paso 3: Instalar dependencias
Con el entorno virtual activado, instalar las librerías necesarias:

```
pip install -r requirements.txt
```

O instalar individualmente:
```
pip install pandas numpy
```

## Cómo ejecutar el proyecto

### Opción A: Usando el menú principal
Desde la carpeta del proyecto, ejecutar:

```
python main.py
```

Se mostrará un menú con todas las opciones. Seleccione el número del ejercicio que desea ejecutar y presione Enter. Después de ver los resultados, presione Enter nuevamente para volver al menú.

### Opción B: Ejecutar un ejercicio individual
Desde la carpeta del proyecto, ejecutar directamente cualquier archivo:

```
python ejercicios\ejercicio_01.py
```

```
python ejercicios\ejemplo_inicial.py
```

## Cómo ejecutar cada ejercicio

| Opción | Archivo | Descripción |
|--------|---------|-------------|
| 1 | `ejercicios\ejemplo_inicial.py` | Ejemplo inicial de limpieza de datos |
| 2 | `ejercicios\ejercicio_01.py` | Identificar valores nulos |
| 3 | `ejercicios\ejercicio_02.py` | Identificar y eliminar duplicados |
| 4 | `ejercicios\ejercicio_03.py` | Rellenar valores nulos |
| 5 | `ejercicios\ejercicio_04.py` | Detectar edades irreales |
| 6 | `ejercicios\ejercicio_05.py` | Normalizar textos |
| 7 | `ejercicios\ejercicio_06.py` | Convertir tipos de datos |
| 8 | `ejercicios\ejercicio_07.py` | Crear columna estado |
| 9 | `ejercicios\ejercicio_08.py` | Limpieza completa |
| 10 | `ejercicios\ejercicio_09.py` | Estado académico |
| 11 | `ejercicios\ejercicio_10.py` | Limpieza de clientes |
| 12 | `ejercicios\ejercicio_11.py` | Clasificación de clientes |
| 13 | `ejercicios\ejercicio_12.py` | Cálculo de ventas y descuentos |
| 14 | `ejercicios\ejercicio_13.py` | Análisis de riesgo financiero |
| 15 | `ejercicios\ejercicio_14.py` | Limpieza general de estudiantes |
| 16 | `ejercicios\ejercicio_15.py` | Rendimiento académico |
| 17 | `ejercicios\ejercicio_16.py` | Análisis de pedidos |
| 18 | `ejercicios\ejercicio_17.py` | Limpieza de empleados |
| 19 | `ejercicios\ejercicio_18.py` | Limpieza y transformación de productos |

## Explicación de las funciones principales de Pandas y NumPy

### pandas
Librería principal para manipulación y análisis de datos en Python. Proporciona la estructura DataFrame, que es como una tabla de Excel en memoria.

### numpy
Librería para operaciones matemáticas y trabajo con arreglos numéricos. Se usa para representar valores faltantes como `np.nan`.

### DataFrame
Estructura de datos bidimensional de Pandas con filas y columnas. Cada columna puede tener un tipo de dato diferente.

### fillna()
Rellena valores faltantes (NaN/None) con un valor específico. Ejemplo: `df['edad'].fillna(20)` rellena edades vacías con 20.

### mean()
Calcula el promedio aritmético de una columna. Ejemplo: `df['nota'].mean()` devuelve el promedio de las notas.

### median()
Calcula la mediana (valor del medio) de una columna. Ejemplo: `df['edad'].median()` devuelve la mediana de las edades.

### loc
Permite seleccionar filas y columnas basándose en condiciones. Ejemplo: `df.loc[df['edad'] > 100, 'edad'] = 20` reemplaza edades mayores a 100 por 20.

### duplicated()
Devuelve una serie de booleanos indicando qué filas son duplicadas (marca True en duplicados excepto la primera aparición).

### duplicated().sum()
Cuenta cuántas filas duplicadas existen en el DataFrame.

### drop_duplicates()
Elimina filas duplicadas, manteniendo solo la primera aparición de cada una.

### str.strip()
Elimina espacios en blanco al principio y al final de cada texto en una columna.

### str.title()
Convierte texto a formato título (primera letra de cada palabra en mayúscula).

### value_counts()
Cuenta cuántas veces aparece cada valor único en una columna.

### astype()
Convierte una columna a un tipo de dato diferente. Ejemplo: `df['edad'].astype(int)` convierte edad a número entero.

### info()
Muestra información general del DataFrame: número de filas, columnas, tipos de datos y valores no nulos.

### describe()
Muestra estadísticas descriptivas: conteo, promedio, desviación estándar, mínimo, cuartiles y máximo.

### isnull()
Devuelve True donde hay valores faltantes (NaN o None) y False donde no los hay.

### notnull()
Devuelve True donde NO hay valores faltantes y False donde los hay. Es el opuesto de isnull().

## Descripción de los 18 ejercicios

### Ejercicio 1 – Identificar valores nulos
Crea un DataFrame con datos que incluyen valores vacíos. Usa `isnull()` para detectar cuáles celdas están vacías y `isnull().sum()` para contar cuántos faltan por columna.

### Ejercicio 2 – Identificar y eliminar duplicados
Crea un DataFrame con filas repetidas. Usa `duplicated()` para identificarlas, `duplicated().sum()` para contarlas y `drop_duplicates()` para eliminarlas.

### Ejercicio 3 – Rellenar valores nulos
Crea un DataFrame con edades y notas faltantes. Rellena edades con la mediana (`median()`) y notas con el promedio (`mean()`), usando `fillna()`.

### Ejercicio 4 – Detectar edades irreales
Crea un DataFrame con edades mayores a 100 (imposibles). Detecta esas filas, calcula la mediana y usa `loc` para reemplazar las edades incorrectas por la mediana.

### Ejercicio 5 – Normalizar textos
Crea una columna de ciudades con espacios y mayúsculas inconsistentes. Usa `str.strip()` para quitar espacios y `str.title()` para formato título.

### Ejercicio 6 – Convertir tipos de datos
Crea un DataFrame con edades y notas como texto. Usa `astype()` para convertir edad a entero y nota a decimal. Muestra los tipos antes y después con `dtypes`.

### Ejercicio 7 – Crear columna estado
Crea un DataFrame con notas. Crea una columna "estado" que dice "Aprobado" si la nota es >= 4.0 y "Reprobado" si es menor, usando `loc`.

### Ejercicio 8 – Limpieza completa
Combina todas las técnicas anteriores: eliminar duplicados, tratar nulos, corregir edades, normalizar textos y crear columna estado.

### Ejercicio 9 – Estado académico
Crea un DataFrame con notas y asistencia. Clasifica cada estudiante en: Excelente, Bueno, Regular o Bajo, usando condiciones compuestas con `loc`.

### Ejercicio 10 – Limpieza de clientes
Limpia datos de clientes: eliminar duplicados, corregir edades inválidas (<0 o >100), rellenar edad con mediana, rellenar compras con promedio, rellenar ciudad con "Desconocida" y normalizar nombres de ciudades.

### Ejercicio 11 – Clasificación de clientes
Clasifica clientes en segmentos según sus compras: Bronce (<200000), Plata (>=200000), Oro (>=400000), Premium (>=700000).

### Ejercicio 12 – Cálculo de ventas y descuentos
Calcula total_venta (precio × cantidad). Aplica descuento del 10% si total_venta >= 200000, o 5% en otros casos. Calcula valor_final.

### Ejercicio 13 – Análisis de riesgo financiero
Calcula ratio_deuda (deuda / ingreso). Clasifica riesgo: Bajo (<0.2), Medio (0.2 a 0.5), Alto (>0.5).

### Ejercicio 14 – Limpieza general de estudiantes
Combina limpieza completa de datos de estudiantes: eliminar duplicados, tratar nulos, corregir edades inválidas, normalizar ciudades y crear columna estado.

### Ejercicio 15 – Rendimiento académico
Calcula promedio de dos notas, rellena nulos con el promedio correspondiente, crea columna promedio_final, estado (Aprobado/Reprobado) y rendimiento (Excelente, Bueno, Regular, Bajo). Muestra resumen estadístico con `describe()`.

### Ejercicio 16 – Análisis de pedidos
Analiza un DataFrame de pedidos: muestra primeras 3 filas con `head(3)`, cuenta nulos por columna, encuentra duplicados exactos, conta valores únicos con `nunique()` y muestra información general con `info()`.

### Ejercicio 17 – Limpieza de empleados
Limpia datos de empleados: eliminar duplicados, rellenar salarios con mediana por departamento, nombres faltantes con "Empleado Desconocido", fechas con la más común (`mode()`), y Performance_Score con media por departamento.

### Ejercicio 18 – Limpieza y transformación de productos
Normaliza nombres de productos, estandariza categorías (quita acentos y formato título), convierte precios de USD a EUR (tasa 0.92), convierte peso de gramos a kilogramos, extrae valor numérico de ratings, y crea columna Stock_Status (Bajo, Medio, Alto).

## Estructura de carpetas

```
LimpiezaDatos_ADSO/
├── venv/                    # Entorno virtual de Python
├── ejercicios/
│   ├── ejemplo_inicial.py   # Ejemplo inicial de limpieza de clase
│   ├── ejercicio_01.py      # Ejercicio 1
│   ├── ejercicio_02.py      # Ejercicio 2
│   ├── ejercicio_03.py      # Ejercicio 3
│   ├── ejercicio_04.py      # Ejercicio 4
│   ├── ejercicio_05.py      # Ejercicio 5
│   ├── ejercicio_06.py      # Ejercicio 6
│   ├── ejercicio_07.py      # Ejercicio 7
│   ├── ejercicio_08.py      # Ejercicio 8
│   ├── ejercicio_09.py      # Ejercicio 9
│   ├── ejercicio_10.py      # Ejercicio 10
│   ├── ejercicio_11.py      # Ejercicio 11
│   ├── ejercicio_12.py      # Ejercicio 12
│   ├── ejercicio_13.py      # Ejercicio 13
│   ├── ejercicio_14.py      # Ejercicio 14
│   ├── ejercicio_15.py      # Ejercicio 15
│   ├── ejercicio_16.py      # Ejercicio 16
│   ├── ejercicio_17.py      # Ejercicio 17
│   └── ejercicio_18.py      # Ejercicio 18
├── datos/                   # Carpeta para archivos de datos
├── resultados/              # Carpeta para guardar resultados
├── main.py                  # Menú principal del programa
├── requirements.txt         # Librerías necesarias
└── README.md                # Este archivo
```

## Notas importantes

- No se utiliza XAMPP, Laravel, PHP, React, Node.js ni bases de datos SQL.
- Todo el proyecto se ejecuta en Python con Pandas y NumPy.
- Los resultados se muestran en la terminal/consola.
- Para ejecutar en Visual Studio Code, abra la carpeta `C:\LimpiezaDatos_ADSO` y use la terminal integrada.