"""
Solución Problema 2 - Fase 5: Evaluación Final POA
Fundamentos de Programación (213022) - UNAD
Gestión de menú de restaurante y aplicación de promoción del 15 %.
"""

# Matriz con al menos 6 productos: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Bandeja Paisa", "Platos fuertes", 32000],
    ["Sancocho de Gallina", "Platos fuertes", 28000],
    ["Arroz con Pollo", "Platos fuertes", 22000],
    ["Jugo Natural de Mango", "Bebidas", 8000],
    ["Limonada de Coco", "Bebidas", 26000],
    ["Flan de Caramelo", "Postres", 12000],
    ["Torta de Chocolate", "Postres", 27000],
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
DESCUENTO = 0.15


def calcular_precio_final(producto: list, categoria_objetivo: str, umbral: float, descuento: float = 0.15) -> tuple[float, bool]:
    """
    Calcula el precio final de un producto según categoría objetivo y umbral de precio base.
    Retorna una tupla: (precio_final, aplica_descuento).
    """
    _, categoria, precio_base = producto

    # Normalizamos textos para evitar problemas por mayúsculas/minúsculas o espacios
    misma_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral

    if misma_categoria and supera_umbral:
        precio_final = precio_base * (1 - descuento)
        return precio_final, True

    return float(precio_base), False


def mostrar_menu_promocional(matriz_menu: list, categoria_objetivo: str, umbral: float) -> None:
    """Muestra el nombre, precio base y precio final de cada producto del menú."""
    print("=" * 72)
    print(f"PROMOCIÓN ACTIVA: 15% dto. en '{categoria_objetivo}' con precio base > ${umbral:,.0f}")
    print("=" * 72)
    print(f"{'Producto':<24} | {'Precio base':>12} | {'Precio final':>12} | {'Estado'}")
    print("-" * 72)

    for producto in matriz_menu:
        nombre, _, precio_base = producto
        precio_final, tiene_descuento = calcular_precio_final(producto, categoria_objetivo, umbral, DESCUENTO)
        estado = "Promoción (15%)" if tiene_descuento else "Precio normal"

        print(f"{nombre:<24} | ${precio_base:>11,.0f} | ${precio_final:>11,.0f} | {estado}")

    print("=" * 72)


if __name__ == "__main__":
    mostrar_menu_promocional(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)