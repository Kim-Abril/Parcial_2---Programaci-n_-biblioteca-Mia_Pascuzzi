ANIO_ACTUAL = 2026
menu_principal = """
        MENU:
[1] Alta de libro
[2] Registrar un préstamo o devolución.
[3] Consultar estadísticas.
[4] Mostrar catálogo ordenado.
[5] Salir.
"""
menu_tres = """
        CONSULTAR ESTADISTICAS:
[1] Libro más solicitado.
[2] Género con mayor cantidad de préstamos.
[3] Porcentaje de libros que nunca fueron prestados.
[4] Cantidad de libros sin stock disponible.
[5] Promedio de antigüedad de los libros.
"""
menu_cuatro = """
        OPCIONES DE ORDENAMIENTO
[1] Título
[2] Género
[3] Año
"""

def transformar_datos_archivo()->list[dict]:
    """Documentación:/n
    Lee los datos de cada linea del archivo csv, limpia espacio y salto de linea
    al principio y al final, luego guarda en una lista subcadenas del dato limpio,
    el primer elemento de la lista es el encabeza por lo tanto las claves
    y los demas elementos son los valores de los libro. Se guarda en un diccionario.
    Para después cada libro se guarda como elemento de una lista_libros./n
    Return: Retorna una lista como elemento son diccionarios 
    """
    lista_libros = []
    with open("Parcial_2/libros.csv", "r") as archivo:
        datos = archivo.read()
    datos_limpios = datos.strip()
    lista_datos_sepa = datos_limpios.split("\n")
    for i in range(len(lista_datos_sepa)):
        if i == 0:
            claves = lista_datos_sepa[i].split(",")
        else:
            dicc_libro = {}
            valores = lista_datos_sepa[i].split(",")
            for j in range(len(claves)):
                dicc_libro.update({claves[j].lower():valores[j]})
            lista_libros.append(dicc_libro)
    return lista_libros

lista_libros = transformar_datos_archivo()

def validar_titulo_autor(cadena:str)->str:
    """Documentación:/n
    Valida si cadena está dentro del rango permitido.
    Si no, devuelve un error reiniciando el bucle.
    Parámetros:
        - cadena (str) cadena de caracteres a evaluar su longitud 
    Return: str -> devuelve la cadena evaluada con el método title.
    """
    while len(cadena) < 3 or len(cadena) > 50:
        cadena = input("❌ ERROR ❌\nIngrese nuevamente (entre 3 y 50 caracteres): ")
    return cadena.title()

def validar_genero(genero:str)->str:
    """Documentación:/n
    Valida tres caracteres de la cadena. normaliza el dato con el metodo capitalice, y
    dependiendo de la cadena ingresada por input se completara la palabra correctamente.
    .capitalize() metodo de string que transforma el primer elemento de la cadena
    en una letra mayusculas y las demas en minusculas devuelve un string nuevo
    Parámetros:
        - genero (str) cadena de caracteres a verificar.
    Return: str -> cadena de caracter completa con metodo capitalice.."""
    genero = genero.capitalize()
    while True:
            if (genero[:3] != "Cie" and genero[:3] != "Thr" and
            genero[:3] != "Cla" and genero[:3] != "Fan" and genero[:3] != "His"):
                genero = input("❌ ERROR ❌\n(Ciencia ficcion, Thriller, Clasicos, Fantasia, Historia)\nIngrese nuevamente el género: ")
                genero = genero.capitalize()
            else:
                if genero[:3] == "Cie":
                    genero = "Ciencia ficcion"
                elif genero[:3] == "Thr":
                    genero = "Thriller"
                elif genero[:3] == "Cla":
                    genero = "Clasicos"
                elif genero[:3] == "Fan":
                    genero = "Fantasia"
                elif genero[:3] == "His":
                    genero = "Historia"
                return genero

def validar_anio(anio:int, anio_actual:int)->int:
    """Documentación:/n
    Valida el dato pasado por parametros. Lo castea a entero y compara si 
    es menor al año xxxx o mayor a año actual:
    Parámetros:
        - anio (int) año a validar
        - anio_actual (int) año actual (límite del rango)
    Return: int -> año validado"""
    anio = int(anio)
    while anio < 1500 or anio > anio_actual:
        anio = int(input("❌ERROR❌\nIngrese nuevamente el año (mayor a 1500): "))
    return anio

def validar_stock_prestamos(dato:int)->int:
    """Documentación:/n
    Evalua si un dato entero es negativo, si lo es, da error
    Parámetros:
        - dato (int) dato entero a validar.
    Return: int -> devuelve el dato entero validado"""
    dato = int(dato)
    while dato < 0:
        dato = int(input("❌ERROR❌\nIngrese nuevamente (no puede ser negativo): "))
    return dato

def listar_claves(lista_libros:list[dict])->list:
    "Documentación: 
    claves = list(lista_libros[0].keys())
    return claves

claves = listar_claves(lista_libros)

def generar_isbn(lista_libros:list[dict])->str:
    ultimo_isbn = lista_libros[-1]["isbn"]
    lista_caracteres_isbn = []
    for digito in ultimo_isbn:
        if digito != "-":
            lista_caracteres_isbn.append(digito)
        else:
            continue
    indice = (len(lista_caracteres_isbn) - 1)
    while indice >= 0:
        if lista_caracteres_isbn[indice] == '9':
            lista_caracteres_isbn[indice] = '0'
            indice -= 1
            continue
        else:
            digito = int(lista_caracteres_isbn[indice])
            digito += 1
            digito = str(digito)
            lista_caracteres_isbn[indice] = digito
            break
    if indice == -1:
        lista_caracteres_isbn[0] = '1'

    isbn = ""
    for i in range(len(lista_caracteres_isbn)):
        isbn += lista_caracteres_isbn[i]
    #  3-1-2-6-1
    isbn = "-".join([isbn[:3], isbn[3:4], isbn[4:6], isbn[6:12], isbn[12:13]])
    return isbn

def verificar_isbn_repetido(lista_libros:list[dict], isbn:str)->str:
    while True:
        isbn_repetido = False
        for libro in lista_libros:
            if libro["isbn"] == isbn:
                isbn_repetido = True
                break
        if isbn_repetido == False:
            return isbn
        isbn = generar_isbn(lista_libros)

def dar_alta(lista_libros:list[dict], claves:list, anio_actual:int)->dict:
    """Documentación:\n
    Dar de alta un libro a la vez
    otra función, validar datos
    otra función, crear isbn"""
    valores = []
    isbn_nuevo = generar_isbn(lista_libros)
    isbn = verificar_isbn_repetido(lista_libros, isbn_nuevo)
    valores.append(isbn)
    
    titulo = input("Ingrese título: ")
    valores.append(validar_titulo_autor(titulo))
    
    autor = input("Ingrese nombre del autor: ")
    valores.append(validar_titulo_autor(autor))
    
    genero = input("Ingrese genero: ")
    valores.append(validar_genero(genero))
    
    anio = input("Ingrese año: ")
    valores.append(validar_anio(anio, anio_actual))
    
    stock = input("Ingrese cantidad de stock: ")
    valores.append(validar_stock_prestamos(stock))
    
    cantidad_prestamos = 0
    valores.append(cantidad_prestamos)

    libro = {}
    for i in range(len(valores)):
        libro.update({claves[i]:str(valores[i])})
    return libro

def anexar_archivo(libro: dict, claves: list):
    with open("Parcial_2/libros.csv", "r") as archivo:
        contenido = archivo.read()
    
    tiene_salto = False
    if contenido == "" or contenido[-1] == "\n":
        tiene_salto = True
    
    with open("Parcial_2/libros.csv", "a") as archivo:
        if tiene_salto == False: 
            archivo.write("\n")
        valores = []
        for clave in claves:
            valores.append(str(libro[clave]))
        archivo.write(",".join(valores) + "\n")

def calcular_ancho(lista_dic:list[dict], claves:list)->dict:
    ancho = {}
    for clave in claves:
        ancho[clave] = len(clave)
    for i in range(len(lista_dic)):
        for clave in claves:
            valor = lista_dic[i][clave]
            if len(valor) > ancho[clave]:
                ancho[clave] = len(valor)
    return ancho

def mostrar_tabla_libros(lista_libros:list[dict], claves:list, clave_a_omitir:str = None)->str:
    ancho = calcular_ancho(lista_libros, claves)
    libros = ""
    encabezado = ""
    for clave in claves:
        if clave == clave_a_omitir:
            continue
        encabezado += f"{(clave.upper()):^{ancho[clave]}}  |  "
    for i in range(len(lista_libros)):
        valores = ""
        for clave in claves:
            if clave == clave_a_omitir:
                continue
            valor = lista_libros[i][clave]
            valores += f"{(valor):^{ancho[clave]}}  |  "
        libros += valores + "\n"
    tabla_a_mostrar = f"{encabezado}\n{libros}"
    return tabla_a_mostrar

def verificar_isbn(isbn:str)->str:
    isbn_limpio = ""
    for caracter in isbn:
        if caracter != "-":
            isbn_limpio += caracter
        else:
            continue
    while len(isbn_limpio) != 13 and len(isbn_limpio) != 17:
        isbn = input("Ingrese nuevamente ISBN (sin guiones): ")
        isbn_limpio = ""
        for caracter in isbn:
            if caracter != "-":
                isbn_limpio += caracter
            else:
                continue
    
    isbn_a_buscar = ""
    for i in range(len(isbn_limpio)):
        isbn_a_buscar += isbn_limpio[i]
    #  3-1-2-6-1
    isbn_a_buscar = "-".join([isbn_a_buscar[:3], isbn_a_buscar[3], isbn_a_buscar[4:6], isbn_a_buscar[6:12], isbn_a_buscar[12:]])
    return isbn_a_buscar

def buscar_posicion_libro(lista_libros:list[dict], clave:str, valor:str)->dict:
    valor = str(valor)
    for i in range(len(lista_libros)):
        if valor == lista_libros[i][clave]:
            indice = i
    return lista_libros[indice]

def modificar_prestamo_devolucion(libro:dict)->dict:
    """Documentación:\n
    Función que pide al usuario una opción válida para registrar un prestamo o devolución.\n
    Repite el pedido si la opción no es válida.\n
        Retorna:
            str -> opción válida ("1" o "2").
    """
    valor_cantidad_prestamo = int(libro["cantidad_prestamos"])
    valor_stock = int(libro["stock"])

    opcion = input("OPCIONES:\n[1] PRESTAMO\n[2] DEVOLUCIÓN\n")
    match opcion:
        case "1":
            valor_cantidad_prestamo += 1
            libro.update({"cantidad_prestamos":str(valor_cantidad_prestamo)})

            valor_stock -= 1
            libro.update({"stock":str(valor_stock)})
        case "2":
            valor_stock += 1
            libro.update({"stock":str(valor_stock)})
        case _:
            print("Opción invalida")
    return libro

def calcular_valor_max(lista_libros:list[dict], clave:str)->dict:
    valor_max = int(lista_libros[0][clave])
    for i in range(1, len(lista_libros)):
        valor = int(lista_libros[i][clave])
        if valor > valor_max:
            valor_max = valor
    return valor_max

valor_max = calcular_valor_max(lista_libros, "cantidad_prestamos")

def crear_encabezado(claves:list, ancho:dict)->str:
    encabezado = ""
    for clave in claves:
        encabezado += f"{(clave.upper()):^{ancho[clave]}}  |  "
    return encabezado

def filtar_libros(lista_libros:list[dict], claves:list, dato:str, clave_a_buscar:str):
    ancho = calcular_ancho(lista_libros, claves)
    dato = str(dato)
    encabezado = crear_encabezado(claves, ancho)
    libros = ""
    dato_encontrado = False
    for i in range(len(lista_libros)):
        valores = ""
        if dato == lista_libros[i][clave_a_buscar]:
            dato_encontrado = True
            for clave in claves:
                valor = lista_libros[i][clave]
                valores += f"{(valor):^{ancho[clave]}}  |  "
        else:
            continue
        libros += valores + "\n"
    tabla = f"{encabezado}\n{libros}"
    if dato_encontrado == False:
        tabla = "Libro no encontrado"
    return tabla

def presentar_genero(lista_libros:list[dict], clave_a_buscar:str, dato: str)->str:
    libro = buscar_posicion_libro(lista_libros, "cantidad_prestamos", valor_max)
    encabezado = "--- G E N E R O ---"
    valor = libro["genero"]
    tabla = f"{encabezado}\n{valor.upper():^{len(encabezado)}}"
    return tabla

def calcular_valor_min(lista_libros:list[dict], clave:str)->int:
    valor_min = 0
    for i in range(len(lista_libros)):
        valor = int(lista_libros[i][clave])
        if valor == 0:
            valor_min += 1
    return valor_min

def presentar_porcentaje(lista_libros:list[dict], clave:str)->str:
    contador_libros = 0
    for _ in range(len(lista_libros)):
        contador_libros += 1
    cantidad_no_prestados = calcular_valor_min(lista_libros, clave)
    if contador_libros == 0:
        resultado = "❌ERROR❌\nNo hay libros en alta"
    else:
        porcentaje = (cantidad_no_prestados / contador_libros) * 100
        resultado = f"{porcentaje:.2f}%"
    encabezado = "--- P O R C E N T A J E ---"
    tabla = f"{encabezado}\n{resultado:^{len(encabezado)}}"
    return tabla

def presentar_promedio(lista_libros:list[dict], clave:str)->str:
    suma_años = 0
    contador_libros = 0
    for i in range(len(lista_libros)):
        contador_libros += 1
        valor = int(lista_libros[i][clave])
        suma_años += valor
    promedio = suma_años // contador_libros
    encabezado = "--- P R O M E D I O ---"
    resultado = f"{promedio:^{len(encabezado)}}"
    tabla = f"{encabezado}\n{resultado}"
    return tabla

def verificar_criterio(criterio:str):
    """Documentación:\n
    Verifica el criterio de ordenamiento con un bucle, solo los tres primeros carateres
    y lo compara para que sea indiferente entre mayusculas y minusculas impedimento del case_sensitive.
    Parametros:
        - criterio (str) criterio que puede ser ascendente o descendente
    Return:
        str -> retorna el criterio en mayuscula"""
    while True:
        criterio = criterio[:3].upper()
        if criterio[:3] != "ASC" and criterio[:3] != "DES":
            criterio = input("❌ ERROR ❌\nIngrese nuevamente el orden ASC o DES: ")
            criterio = criterio[:3].upper()
        else:
            return criterio[:3]

def ordenar_lista(lista_libros:list[dict], clave:str, criterio:str):
    for i in range(len(lista_libros) - 1): 
        for j in range(i + 1, len(lista_libros)):
            if (criterio == "ASC" and lista_libros[i][clave] > lista_libros[j][clave]) or (
                criterio == "DES" and lista_libros[i][clave] < lista_libros[j][clave]):
                aux = lista_libros[i]
                lista_libros[i] = lista_libros[j] 
                lista_libros[j] = aux
    return lista_libros

def modificar_libro(libro_modificado:dict):
    with open("Parcial_2/libros.csv", "r") as archivo:
        lineas = archivo.readlines()

    encabezado = lineas[0].strip().split(",")

    libros = []
    for linea in lineas[1:]:
        libros.append(linea.strip().split(","))

    valores_nuevos = []
    for valor in libro_modificado.values():
        valores_nuevos.append(valor)

    for libro in libros:
        if libro[0] == valores_nuevos[0]:
            for i in range(len(encabezado)):
                libro[i] = valores_nuevos[i]

    with open("Parcial_2/libros.csv", "w") as archivo:
        archivo.write(",".join(encabezado) + "\n")
        for libro in libros:
            archivo.write(",".join(libro) + "\n")
