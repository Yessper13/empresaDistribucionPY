import pandas as pd
import numpy as np

df = pd.read_csv('cargoSalario.csv')
df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
print("1. ¿Cuántos registros (ventas) hay en total?")
total_registros = len(df)
print("Total de registros:", total_registros)
print("-----------------------------------")

print('2. ¿Cuántas ventas fueron "Cerradas", "Pendientes" y "Canceladas"? (usar .value_counts())')
ventas_estado = df['ESTADO'].value_counts()
print("Ventas por estado:\n", ventas_estado)
print("-----------------------------------")


print("3. ¿Cuál es el valor total de ventas realizadas?")
valor_total_ventas = df['valor_venta'].sum()
print("Valor total de ventas realizadas:", valor_total_ventas)
print("-----------------------------------")

print("4. ¿Cuál es el promedio de comisión pagada por venta cerrada?")
# la comicion sera del 0.5% del valor de la venta
df['comision'] = df['valor_venta'] * 0.5

promedio_comision = df[df['ESTADO'] == 'Cerrado'][['valor_venta', 'comision']]
print("Promedio de comisión pagada por venta cerrada:\n", promedio_comision)
print("-----------------------------------")


print("5. ¿Qué ciudad generó el mayor número de ventas cerradas?")
ventas_ciudad = df[df['ESTADO'] == 'Cerrado']['ciudad'].value_counts()
ciudad_mayor_ventas = ventas_ciudad.idxmax()
print("Ciudad con mayor número de ventas cerradas:", ciudad_mayor_ventas)
print("-----------------------------------")


print("6. ¿Cuál es el valor total de ventas por ciudad? (usar .groupby())")
ventas_por_ciudad = df.groupby('ciudad')['valor_venta'].sum()
print("Valor total de ventas por ciudad:\n", ventas_por_ciudad)
print("-----------------------------------")

print("7. ¿Cuáles son los 5 productos más vendidos (por número de registros)?")
productos_mas_vendidos = df['producto'].value_counts().head(5)
print("5 productos más vendidos:\n", productos_mas_vendidos)
print("-----------------------------------")

print("8. ¿Cuántos productos únicos fueron vendidos?")
productos_unicos = df['producto'].nunique()
print("Número de productos únicos vendidos:", productos_unicos)
print("-----------------------------------")

print("9. ¿Cuál es el vendedor con mayor número de ventas cerradas?")
vendedor_cerradas = df[df['ESTADO'] == 'Cerrado']['vendedor'].value_counts()
vendedor_top = vendedor_cerradas.index[0]
ventas_top = vendedor_cerradas.iloc[0]
print("Vendedor con más ventas cerradas:", vendedor_top)
print("Número de ventas cerradas:", ventas_top)
print("Distribución completa:")
print(vendedor_cerradas)
print("-----------------------------------")

print("10. ¿Cuál es la venta con el mayor valor y qué cliente la realizó?")
venta_max_idx = df['valor_venta'].idxmax()
venta_max = df.loc[venta_max_idx]
print("Venta de mayor valor encontrada:")
print(f"  Cliente: {venta_max['cliente']}")
print(f"  Producto: {venta_max['producto']}")
print(f"  Valor: ${venta_max['valor_venta']:,.0f}")
print(f"  Vendedor: {venta_max['vendedor']}")
print(f"  Ciudad: {venta_max['ciudad']}")
print(f"  Estado: {venta_max['ESTADO']}")
print("-----------------------------------")

print("11. ¿Existen ventas con valor o comisión nula o negativa?")
ventas_problematicas = df[
    (df['valor_venta'].isna()) |
    (df['valor_venta'] <= 0) |
    (df['comision'].isna()) |
    (df['comision'] <= 0)
]
print("Número de ventas problemáticas:", len(ventas_problematicas))
if len(ventas_problematicas) > 0:
    print("Primeras 5 ventas problemáticas:")
    print(ventas_problematicas[['cliente', 'producto', 'valor_venta', 'comision', 'ESTADO']].head())
print("-----------------------------------")

print("12. ¿Cuál es la media de ventas por mes?")
df['mes'] = df['fecha'].dt.month
media_ventas_mes = df.groupby('mes')['valor_venta'].mean()
print("Media de ventas por mes:")
for mes, media in media_ventas_mes.items():
    print(f"  Mes {mes}: ${media:,.0f}")
print("-----------------------------------")

print("13. ¿Cuál fue el mes con más ventas cerradas?")
ventas_cerradas_mes = df[df['ESTADO'] == 'Cerrado']['mes'].value_counts()
mes_top_cerradas = ventas_cerradas_mes.index[0]
cantidad_mes_top = ventas_cerradas_mes.iloc[0]
print("Mes con más ventas cerradas:", f"Mes {mes_top_cerradas}")
print("Número de ventas cerradas:", cantidad_mes_top)
print("Distribución por mes:")
print(ventas_cerradas_mes.sort_index())
print("-----------------------------------")

print("14. ¿Cuántas ventas se realizaron en cada trimestre del año?")
df['trimestre'] = df['fecha'].dt.quarter
ventas_trimestre = df['trimestre'].value_counts().sort_index()
print("Ventas por trimestre:")
for trimestre, cantidad in ventas_trimestre.items():
    print(f"  Trimestre {trimestre}: {cantidad} ventas")
print("-----------------------------------")

print("15. ¿Qué productos han sido vendidos en más de 3 ciudades diferentes?")
productos_ciudades = df.groupby('producto')['ciudad'].nunique()
productos_mas_3_ciudades = productos_ciudades[productos_ciudades > 3]
print("Productos vendidos en más de 3 ciudades:\n")
for producto, num_ciudades in productos_mas_3_ciudades.sort_values(ascending=False).items():
    print(f"  {producto}: {num_ciudades} ciudades")
print(f"Total{len(productos_mas_3_ciudades)} productos")
print("-----------------------------------")




print("• ¿Cuál es el valor total de ventas por ciudad?")
ventas_por_ciudad = df.groupby('ciudad')['valor_venta'].sum().sort_values(ascending=False)
print("Valor total de ventas por ciudad (Top 10):")
for i, (ciudad, valor) in enumerate(ventas_por_ciudad.head(10).items(), 1):
    print(f"  {i}. {ciudad}: ${valor:,.0f}")
print(f"\nTotal ciudades: {len(ventas_por_ciudad)}")
print("Ciudad con mayor valor de ventas:", ventas_por_ciudad.index[0])
print(f"Valor: ${ventas_por_ciudad.iloc[0]:,.0f}")
print("-----------------------------------")

print("• ¿Cuál es el promedio de comisión por vendedor?")
comision_por_vendedor = df.groupby('vendedor')['comision'].mean().sort_values(ascending=False)
print("Promedio de comisión por vendedor:")
for vendedor, comision in comision_por_vendedor.items():
    print(f"  {vendedor}: ${comision:,.0f}")
print("\nVendedor con mayor comisión promedio:", comision_por_vendedor.index[0])
print(f"Comisión promedio: ${comision_por_vendedor.iloc[0]:,.0f}")
print("-----------------------------------")

print("• ¿Cuál es el número de ventas por estado y por ciudad?")
ventas_estado_ciudad = df.groupby(['ciudad', 'ESTADO']).size().unstack(fill_value=0)
print("Ventas por estado y ciudad (primeras 10 ciudades):")
print(ventas_estado_ciudad.head(10))
print(f"\nForma del DataFrame: {ventas_estado_ciudad.shape}")

# Análisis adicional por ciudad
print("\nCiudades con mayor número de ventas Cerradas:")
ventas_cerradas_ciudad = ventas_estado_ciudad['Cerrado'].sort_values(ascending=False).head(5)
for ciudad, ventas in ventas_cerradas_ciudad.items():
    print(f"  {ciudad}: {ventas} ventas cerradas")
print("-----------------------------------")

print("• ¿Qué categoría de producto tiene el mayor valor de ventas?")
valor_ventas_producto = df.groupby('producto')['valor_venta'].sum().sort_values(ascending=False)
print("Valor de ventas por producto (Top 5):")
for i, (producto, valor) in enumerate(valor_ventas_producto.head().items(), 1):
    print(f"  {i}. {producto}: ${valor:,.0f}")

producto_top = valor_ventas_producto.index[0]
valor_top = valor_ventas_producto.iloc[0]
print(f"\nProducto con mayor valor de ventas: {producto_top}")
print(f"Valor total: ${valor_top:,.0f}")
print(f"Participación en el total: {(valor_top/valor_ventas_producto.sum()*100):.1f}%")
print("-----------------------------------")

print("• ¿Cuál es el total de ventas mensuales por ciudad?")
# Crear columna de año-mes para agrupar
df['año_mes'] = df['fecha'].dt.to_period('M')
ventas_mensuales_ciudad = df.groupby(['año_mes', 'ciudad'])['valor_venta'].sum().unstack(fill_value=0)

print("Total de ventas mensuales por ciudad - Vista resumida:")
print(f"Período analizado: desde {df['año_mes'].min()} hasta {df['año_mes'].max()}")
print(f"Número de meses únicos: {df['año_mes'].nunique()}")
print(f"Ciudades incluidas: {len(ventas_mensuales_ciudad.columns)}")

# Mostrar los últimos 6 meses como ejemplo
print("\nÚltimos 6 meses (ejemplo):")
print(ventas_mensuales_ciudad.tail(6))

# Análisis del mejor mes por ciudad
mejor_mes_ciudad = ventas_mensuales_ciudad.idxmax()
mejor_valor_ciudad = ventas_mensuales_ciudad.max()

print("\nMejor mes histórico por ciudad (Top 5):")
for ciudad in mejor_valor_ciudad.sort_values(ascending=False).head().index:
    mes = mejor_mes_ciudad[ciudad]
    valor = mejor_valor_ciudad[ciudad]
    print(f"  {ciudad}: {mes} - ${valor:,.0f}")
print("-----------------------------------")

print("• ¿Cuántas ventas cerradas hizo cada vendedor por ciudad?")
ventas_cerradas = df[df['ESTADO'] == 'Cerrado']
ventas_cerradas_vendedor_ciudad = ventas_cerradas.groupby(['vendedor', 'ciudad']).size().unstack(fill_value=0)

print("Ventas cerradas por vendedor y ciudad:")
print(ventas_cerradas_vendedor_ciudad)

# Análisis adicional por vendedor
print("\nResumen por vendedor:")
total_ventas_cerradas_vendedor = ventas_cerradas_vendedor_ciudad.sum(axis=1)
for vendedor, total in total_ventas_cerradas_vendedor.sort_values(ascending=False).items():
    print(f"  {vendedor}: {total} ventas cerradas")

# Mejor combinación vendedor-ciudad
max_ventas = ventas_cerradas_vendedor_ciudad.max().max()
vendedor_top, ciudad_top = None, None

for vendedor in ventas_cerradas_vendedor_ciudad.index:
    for ciudad in ventas_cerradas_vendedor_ciudad.columns:
        if ventas_cerradas_vendedor_ciudad.loc[vendedor, ciudad] == max_ventas:
            vendedor_top, ciudad_top = vendedor, ciudad

print(f"\nMejor combinación vendedor-ciudad:")
print(f"  Vendedor: {vendedor_top}")
print(f"  Ciudad: {ciudad_top}")
print(f"  Ventas cerradas: {max_ventas}")

# Ciudades donde cada vendedor tiene mejor desempeño
print("\nMejor ciudad para cada vendedor:")
for vendedor in ventas_cerradas_vendedor_ciudad.index:
    mejor_ciudad = ventas_cerradas_vendedor_ciudad.loc[vendedor].idxmax()
    ventas_mejor_ciudad = ventas_cerradas_vendedor_ciudad.loc[vendedor, mejor_ciudad]
    print(f"  {vendedor}: {mejor_ciudad} ({ventas_mejor_ciudad} ventas)")
print("-----------------------------------")