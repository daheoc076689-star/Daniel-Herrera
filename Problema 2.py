nombre_estudiante = "Daniel_Herrera_Ocampo"
numero_grupo = "213022_753"
nombre_programa = "Ingenieria_de_Sistemas"
codigo_fuente = "Autoria_Propia"

menu = [
["perro caliente", "comida rapida", 15000],
["salchipapas", "comida rapida", 13000],
["ensalada de frutas", "saludable", 18000],
["bandeja paisa", "plato fuerte", 27000],
["jugo natural", "bebida", 6000],
["agua", "bebida", 3000],
["sopa de verduras", "saludable", 13000],
["pechuga a la plancha", "plato fuerte", 23000]
]

categoria_objetivo = "saludable"
umbral_precio = 15000

def calcular_precio_final(categoria, precio_base):
    """realizar descuento si el plato es saludable y su precio es mayor al umbral"""

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final

print("menu del negocio")
print("/" * 80)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("/" * 80)