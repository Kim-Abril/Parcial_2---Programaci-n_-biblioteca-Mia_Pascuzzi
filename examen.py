from funciones import (menu_principal, menu_tres, menu_cuatro, claves, ANIO_ACTUAL, valor_max, 
                       dar_alta, anexar_archivo, verificar_isbn, filtar_libros, buscar_posicion_libro,
                       modificar_prestamo_devolucion, modificar_libro, presentar_genero, presentar_porcentaje, presentar_promedio,
                       verificar_criterio, ordenar_lista, mostrar_tabla_libros, transformar_datos_archivo)
while True:
    print(menu_principal)
    lista_libros = transformar_datos_archivo()
    opcion = input("Ingrese opción: ")
    match opcion:
        case "1":
            print()
            libro_nuevo = dar_alta(lista_libros, claves, ANIO_ACTUAL)
            anexar_archivo(libro_nuevo, claves)
        case "2":
            isbn_a_verificar = input("\nIngrese ISBN del libro: ")
            isbn = verificar_isbn(isbn_a_verificar)
            print(filtar_libros(lista_libros, claves, isbn, "isbn"))
            libro = buscar_posicion_libro(lista_libros, "isbn", isbn)
            libro_modificado = modificar_prestamo_devolucion(libro)
            modificar_libro(libro_modificado)
            print(filtar_libros(lista_libros, claves, isbn, "isbn"))
        case "3":
            print(menu_tres)
            opcion_3 = input("Ingrese opción: ")
            match opcion_3:
                case "1":
                    print(filtar_libros(lista_libros, claves, valor_max, "cantidad_prestamos"))
                case "2":
                    print(presentar_genero(lista_libros, "cantidad_prestamos", valor_max))
                case "3":
                    print(presentar_porcentaje(lista_libros, "cantidad_prestamos"))
                case "4":
                    print(filtar_libros(lista_libros, claves, "0", "stock"))
                case "5":
                    print(presentar_promedio(lista_libros, "anio"))
                case _:
                    print("Opción invalida")
        case "4":
            print(menu_cuatro)
            opcion_cuatro = input("Ingrese opción: ")
            match opcion_cuatro:
                case "1":
                    criterio = input("¿Será de forma ascendente (ASC) o descendente (DES)?: ")
                    criterio_verificado = verificar_criterio(criterio)
                    tabla_ordenada = ordenar_lista(lista_libros, "titulo", criterio_verificado)
                case "2":
                    criterio = input("¿Será de forma ascendente (ASC) o descendente (DES)?: ")
                    criterio_verificado = verificar_criterio(criterio)
                    tabla_ordenada = ordenar_lista(lista_libros, "genero", criterio_verificado)
                case "3":
                    criterio = input("¿Será de forma ascendente (ASC) o descendente (DES)?: ")
                    criterio_verificado = verificar_criterio(criterio)
                    tabla_ordenada = ordenar_lista(lista_libros, "anio", criterio_verificado)
            print(mostrar_tabla_libros(tabla_ordenada, claves, "stock"))
        case "5":
            break
        case _:
            print("Opción invalida")