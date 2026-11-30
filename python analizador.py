# Analizador lexico en italiano
palabras_reservadas = {
    "stampa": "Imprimir mensaje",
    "leggi": "Capturar datos",
    "intero": "Tipo entero",
    "decimale": "Tipo flotante",
    "stringa": "Tipo cadena"
}
operadores = {
    "+": "Suma",
    "-": "Resta",
    "*": "Multiplicacion",
    "/": "Division",
    "=": "Asignacion"
}
simbolos = {
    "(": "Parentesis de apertura",
    ")": "Parentesis de cierre",
    ";": "Fin de instruccion",
    '"': "Comillas dobles"
}
# Funcion que verifica si un caracter es una letra
def es_letra(c):
    return "a" <= c <= "z" or "A" <= c <= "Z"
# Funcion que verifica si un caracter es un numero
def es_numero(c):
    return "0" <= c <= "9"
# Funcion que muestra el token y su clasificacion
def mostrar_token(token, tipo):
    print(f"{token:<25} {tipo}")
# Funcion que analiza y clasifica el codigo ingresado
def analizar(codigo):
    i = 0
    errores = 0

    print("\nRESULTADO DEL ANALISIS LEXICO")
    print("-" * 65)
    print(f"{'TOKEN':<25} CLASIFICACION")
    print("-" * 65)

    while i < len(codigo):

        c = codigo[i]

        # Ignorar espacios y saltos de linea
        if c in " \n\t\r":
            i += 1

        # Reconocer palabras reservadas e identificadores
        elif es_letra(c) or c == "_":
            palabra = ""

            while i < len(codigo) and (
                es_letra(codigo[i])
                or es_numero(codigo[i])
                or codigo[i] == "_"
            ):
                palabra += codigo[i]
                i += 1

            if palabra in palabras_reservadas:
                mostrar_token(
                    palabra,
                    "Palabra reservada: "
                    + palabras_reservadas[palabra]
                )
            else:
                mostrar_token(palabra, "Identificador")

        # Reconocer numeros enteros y flotantes
        elif es_numero(c):
            numero = ""
            punto = False

            while i < len(codigo):
                if es_numero(codigo[i]):
                    numero += codigo[i]
                    i += 1

                elif codigo[i] == "." and not punto:
                    if i + 1 < len(codigo) and es_numero(codigo[i + 1]):
                        punto = True
                        numero += codigo[i]
                        i += 1
                    else:
                        break

                else:
                    break

            if punto:
                mostrar_token(numero, "Numero flotante")
            else:
                mostrar_token(numero, "Numero entero")

        # Reconocer cadenas de caracteres
        elif c == '"':
            mostrar_token('"', "Comillas de apertura")
            i += 1
            cadena = ""

            while i < len(codigo) and codigo[i] not in '"\n':
                cadena += codigo[i]
                i += 1

            if i < len(codigo) and codigo[i] == '"':
                mostrar_token(cadena, "Cadena de caracteres")
                mostrar_token('"', "Comillas de cierre")
                i += 1
            else:
                mostrar_token(cadena, "Error: cadena sin cerrar")
                errores += 1

        # Reconocer operadores
        elif c in operadores:
            mostrar_token(c, "Operador: " + operadores[c])
            i += 1

        # Reconocer simbolos especiales
        elif c in simbolos:
            mostrar_token(c, "Simbolo: " + simbolos[c])
            i += 1

        # Detectar caracteres no validos
        else:
            mostrar_token(c, "Error lexico")
            errores += 1
            i += 1

    print("-" * 65)
    print("Errores lexicos encontrados:", errores)

    if errores == 0:
        print("Analisis lexico exitoso.")
    else:
        print("Se encontraron errores lexicos.")


# Funcion principal que permite ingresar codigo
def principal():

    while True:
        print("\n===== ANALIZADOR LEXICO ITALIANO =====")
        print("1. Analizar codigo")
        print("2. Salir")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":
            print("\nEscribe el codigo en italiano.")
            print("Escribe FIN para terminar la captura.\n")

            codigo = ""

            while True:
                linea = input()

                if linea == "FIN":
                    break

                codigo += linea + "\n"

            analizar(codigo)

        elif opcion == "2":
            print("Programa finalizado.")
            break

        else:
            print("Opcion incorrecta.")


# Iniciar el programa
principal()
