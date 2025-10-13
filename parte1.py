def verificar_numeros_romanos(numero_romano: str) -> bool:
    """
    Verifica si una cadena de caracteres es un número romano válido.
    """
    caracteres_validos = "IVXLCDM"
    posicion_i = 0
    validacion = True

    while posicion_i < len(numero_romano) and validacion:
        caracter_valido = False
        posicion_j = 0

        while posicion_j < len(caracteres_validos) and not caracter_valido:
            if numero_romano[posicion_i] == caracteres_validos[posicion_j]:
                caracter_valido = True
            posicion_j += 1
        
        if not caracter_valido:
            validacion = False
        
        posicion_i += 1

    return validacion


###Verificación de la función###    

numeros_romanos = "XVL"
print(verificar_numeros_romanos(numeros_romanos))

numeros_no_romanos = "ABC"
print(verificar_numeros_romanos(numeros_no_romanos))

