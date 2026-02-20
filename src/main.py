from data.biblioteca import libros, categorias
from utils.operaciones import (
    mostrar_disponibles,
    buscar_por_paginas,
    contar_libros,
    promedio_paginas,
    agregar_categoria
)

while True:
    print("\n== BIBLIOTECA ==")
    print("1. Ver libros disponibles")
    print("2. Buscar libros cortos (menos de 400 paginas)")
    print("3. Ver estadísticas")
    print("4. Agregar categoria")
    print("5. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        mostrar_disponibles(libros)

    elif opcion == "2":
        buscar_por_paginas(libros, 400)

    elif opcion == "3":
        total = contar_libros(libros)
        promedio = promedio_paginas(libros)

        print(f"\n Total de libros: {total}")
        print(f"Promedio de paginas: {promedio:.2f}")

    elif opcion == "4":
        nueva = input("Ingrese la nueva categoria: ")
        agregar_categoria(categorias, nueva)

    elif opcion == "5":
        print("Saliendo del sistema...")
        break

    else:
        print("Opcion invalida.")