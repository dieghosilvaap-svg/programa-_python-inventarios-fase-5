# 1. Matriz de inventario con 5 los artículos
# Formato y posiciones: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["2601", "Cuadernos", 15, 20],
    ["2605", "Bolígrafos", 50, 30],
    ["2606", "Lápices", 8, 25],
    ["2604", "Borradores", 40, 40],
    ["2733", "Reglas", 5, 15]
]

# 2. Módulo (función) para determinar la cantidad exacta a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    # Lógica de la funcion
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 3. Salida: Imprimir la lista de pedidos y alinea ordenadamente
print("=== LISTA DE PEDIDOS REQUERIDOS ===")
print(f"{'Artículo':<15} | {'Cantidad a Pedir':<15}")
print("-" * 35)
