# Matriz inicial con productos: [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Comida Rápida", 12000],
    ["Pizza", "Comida Rápida", 18000],
    ["Ensalada", "Saludable", 10000],
    ["Sopa", "Tradicional", 8000],
    ["Sushi", "Internacional", 25000],
    ["Jugo Natural", "Bebida", 6000]
]

# Función para calcular precio final con promoción
def aplicar_promocion(categoria_objetivo, umbral, producto):
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * 0.85  # 15% descuento
    else:
        precio_final = precio_base
    return precio_final

# Mostrar resultados
print("Menú con promoción aplicada:")
for producto in menu:
    precio_final = aplicar_promocion("Comida Rápida", 15000, producto)
    print(f"{producto[0]} ({producto[1]}): Base = {producto[2]}, Final = {precio_final}")