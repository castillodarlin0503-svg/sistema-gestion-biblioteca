from models.libro import Libro

def promedio_paginas(libros: list[Libro]):
    """Calcula el promedio de páginas de todos los libros"""
    total_paginas = 0

    for libro in libros:
        total_paginas += libro["paginas"]

    return total_paginas / len(libros)


def contar_libros(libros: list[Libro]):
    """Retorna la cantidad total de libros"""
    return len(libros)


def mostrar_disponibles(lista_libros: list[Libro]):
    """Muestra solo los libros que están disponibles"""
    print("\n Libros disponibles:")
    encontrados = False

    for libro in lista_libros:
        if libro["disponible"]:
            print(f"- {libro['titulo']} ({libro['paginas']} paginas)")
            encontrados = True

    if not encontrados:
        print("No hay libros disponibles.")


def buscar_por_paginas(lista_libros: list[Libro], max_paginas: int):
    """Muestra libros con menos páginas que max_paginas"""
    print(f"\n Libros con menos de {max_paginas} paginas:")
    encontrados = False

    for libro in lista_libros:
        if libro["paginas"] < max_paginas:
            print(f"- {libro['titulo']} ({libro['paginas']} paginas)")
            encontrados = True

    if not encontrados:
        print("No se encontraron libros.")


def agregar_categoria(set_categorias: set[str], nueva_categoria: str):
    """Agrega una nueva categoría al set"""
    if nueva_categoria in set_categorias:
        print(" Esa categoría ya existe.")
    else:
        set_categorias.add(nueva_categoria)
        print(f" Categoría '{nueva_categoria}' agregada correctamente.")