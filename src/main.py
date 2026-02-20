from models.libro import Libro

def promedio_paginas(libros: list[Libro]):
    total_paginas = 0
    for libro in libros:
        total_paginas += libro["paginas"]
    return total_paginas / len(libros)


def contar_libros(libros: list[Libro]):
    return len(libros)


def mostrar_disponibles(lista_libros: list[Libro]):
    print("\n📚 Libros disponibles:")
    encontrados = False

    for libro in lista_libros:
        if libro["disponible"]:
            print(f"- {libro['titulo']} ({libro['paginas']} páginas)")
            encontrados = True

    if not encontrados:
        print("No hay libros disponibles.")


def buscar_por_paginas(lista_libros: list[Libro], max_paginas: int):
    print(f"\n📖 Libros con menos de {max_paginas} páginas:")
    encontrados = False

    for libro in lista_libros:
        if libro["paginas"] < max_paginas:
            print(f"- {libro['titulo']} ({libro['paginas']} páginas)")
            encontrados = True

    if not encontrados:
        print("No se encontraron libros.")


def agregar_categoria(set_categorias: set[str], nueva_categoria: str):
    if nueva_categoria in set_categorias:
        print("⚠ Esa categoría ya existe.")
    else:
        set_categorias.add(nueva_categoria)
        print(f"✅ Categoría '{nueva_categoria}' agregada correctamente.")