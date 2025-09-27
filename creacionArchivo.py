import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configuración inicial
np.random.seed(42)  # Para reproducibilidad
random.seed(42)
n_filas = 10000

# Datos para las columnas
nombres_empresas = [
    'Tech Solutions SA', 'Importaciones Colombia', 'Electro Hogar Ltda',
    'Distribuciones Andinas', 'Comercializadora Digital', 'Servicios Integrales',
    'Grupo Empresarial Norte', 'Corporación Sur', 'Almacenes El Éxito',
    'Supermercados Olímpica', 'Alkosto', 'Ktronix', 'Flamingo', 'Panamericana',
    'Home Center', 'Éxito', 'Jumbo', 'Metro', 'Carulla', 'Makro'
]

nombres_personas = [
    'María González', 'Carlos Rodríguez', 'Ana Martínez', 'Luis Pérez',
    'Laura López', 'Javier Hernández', 'Sofia Díaz', 'Miguel Sánchez',
    'Elena Ramírez', 'David Torres', 'Isabel Castro', 'Andrés Reyes',
    'Carmen Mendoza', 'Fernando Silva', 'Patricia Rojas'
]

productos = ['neveras', 'lavadoras', 'portatiles', 'microondas', 'televisores',
             'tablets', 'aires acondicionados', 'cocinas', 'hornos', 'licuadoras']

ciudades_colombia = [
    'Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena',
    'Bucaramanga', 'Pereira', 'Manizales', 'Cúcuta', 'Ibagué',
    'Villavicencio', 'Santa Marta', 'Montería', 'Valledupar',
    'Pasto', 'Neiva', 'Armenia', 'Sincelejo', 'Popayán', 'Tunja'
]

vendedores = ['Carlos Ruiz', 'Ana García', 'Pedro Martínez', 'Laura Fernández']

estados = ['Cerrado', 'Pendiente', 'Cancelado']


# Función para generar fechas aleatorias entre 2020 y 2025
def generar_fecha():
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2025, 12, 31)
    random_days = random.randint(0, (end_date - start_date).days)
    return start_date + timedelta(days=random_days)


# Función para generar datos con vacíos controlados
def generar_dato_con_vacios(opciones, prob_vacio=0.01):
    if random.random() < prob_vacio:
        return np.nan
    return random.choice(opciones)


# Generar los datos
datos = []

for i in range(n_filas):
    # Decidir si es empresa o persona (70% empresas, 30% personas)
    if random.random() < 0.7:
        cliente = generar_dato_con_vacios(nombres_empresas)
    else:
        cliente = generar_dato_con_vacios(nombres_personas)

    producto = generar_dato_con_vacios(productos)
    precio = generar_dato_con_vacios(list(range(200000, 2000001, 10000)))
    cantidad = generar_dato_con_vacios(list(range(1, 21)))
    ciudad = generar_dato_con_vacios(ciudades_colombia)
    vendedor = generar_dato_con_vacios(vendedores)
    fecha = generar_fecha() if random.random() > 0.01 else np.nan
    estado = generar_dato_con_vacios(estados)

    # Calcular valor de venta (precio * cantidad)
    if pd.notna(precio) and pd.notna(cantidad):
        valor_venta = precio * cantidad
    else:
        valor_venta = np.nan

    datos.append({
        'cliente': cliente,
        'producto': producto,
        'precio': precio,
        'cantidad': cantidad,
        'ciudad': ciudad,
        'vendedor': vendedor,
        'fecha': fecha,
        'ESTADO': estado,
        'valor_venta': valor_venta
    })

# Crear DataFrame
df = pd.DataFrame(datos)

# Generar 5% de datos duplicados
n_duplicados = int(n_filas * 0.05)
indices_duplicar = np.random.choice(df.index, n_duplicados, replace=False)
filas_duplicadas = df.loc[indices_duplicar].copy()
df = pd.concat([df, filas_duplicadas], ignore_index=True)

# Mezclar el DataFrame
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Generar 1% de filas completamente vacías
n_filas_vacias = int(len(df) * 0.01)
indices_vacios = np.random.choice(df.index, n_filas_vacias, replace=False)
df.loc[indices_vacios] = np.nan

# Asegurar que la columna de fecha tenga el formato correcto
df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')

# Mostrar información del dataset
print("Información del dataset:")
print(f"Total de filas: {len(df)}")
print(f"Total de columnas: {len(df.columns)}")
print("\nPrimeras 10 filas:")
print(df.head(10))
print("\nEstadísticas descriptivas:")
print(df.describe())
print("\nValores nulos por columna:")
print(df.isnull().sum())

# Guardar el archivo CSV
df.to_csv('cargoSalario.csv', index=False, encoding='utf-8')

print(f"\nArchivo 'cargoSalario.csv' generado exitosamente!")
print(f"Tamaño del archivo: {len(df)} filas × {len(df.columns)} columnas")