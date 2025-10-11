import os

def crear_matriz(cantidad_filas: int, cantidad_columnas: int, valor_inicial: any) -> list:
    """
    Crea una matriz (lista de listas) con las dimensiones especificadas y un valor inicial a escoger.

    :param cantidad_filas: Número de filas de la matriz.
    :param cantidad_columnas: Número de columnas de la matriz.
    :param valor_inicial: Valor con el que se llenará cada elemento de la matriz.
    :return: Matriz creada.
    """
    matriz = [[valor_inicial] * cantidad_columnas for _ in range(cantidad_filas)]
    return matriz

def conseguir_str(mensaje: str, mensaje_error: str) -> str:
    """
    Solicita al usuario que ingrese una cadena de texto y valida que no esté vacía.
    """
    str_ingresado = input(mensaje + " ")

    if len(str_ingresado) == 0:
        print(mensaje_error)
        return conseguir_str(mensaje, mensaje_error)
    else:
        return str_ingresado

def conseguir_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float) -> float:
    """
    Solicita al usuario que ingrese un número flotante dentro de un rango específico y valida la entrada.
    """
    float_ingresado = float(input(mensaje + " "))
    if float_ingresado < minimo or float_ingresado > maximo:
        print(mensaje_error)
        return conseguir_float(mensaje, mensaje_error, minimo, maximo)
    else:
        return float_ingresado


def verificar_elemento(elemento: str, lista: list) -> bool:
    """
    Verifica si un elemento ingresado está en la lista proporcionada.
    """
    bandera = False
    for i in range(len(lista)):
        if lista[i] == elemento:
            bandera = True
            break
    return bandera

def comprar_acciones(usuarios: list, empresas: list, precios: list, acciones: list) -> list:
    """
    Permite registrar una transacción de compra de acciones.
    Actualiza la matriz 'acciones' con la cantidad comprada e imprime el total invertido.
    """
    usuario_ingresado = conseguir_str("Ingrese su nombre de usuario:", "Error: nombre inválido.")
    while verificar_elemento(usuario_ingresado, usuarios) == False:
        print("Error: el usuario no existe.")
        usuario_ingresado = conseguir_str("Ingrese su nombre de usuario:", "Error: nombre inválido.")
    
    empresa_ingresada = conseguir_str("Ingrese la acción que desea comprar:", "Error: acción inválida.")
    while verificar_elemento(empresa_ingresada, empresas) == False:
        print("Error: la acción no existe.")
        empresa_ingresada = conseguir_str("Ingrese la acción que desea comprar:", "Error: acción inválida.")
    
    cantidad = conseguir_float("¿Cuántas acciones desea comprar?:", "Error: cantidad inválida.", 0, 500)
    
    # Buscar posición del usuario y la empresa
    pos_usuario = -1
    pos_empresa = -1

    for i in range(len(usuarios)):
        if usuarios[i] == usuario_ingresado:
            pos_usuario = i
            break

    for j in range(len(empresas)):
        if empresas[j] == empresa_ingresada:
            pos_empresa = j
            break

    # Actualizar matriz de acciones
    acciones[pos_usuario][pos_empresa] += cantidad

    # Calcular total invertido
    precio = precios[pos_empresa]
    total = cantidad * precio

    return [usuario_ingresado, empresa_ingresada, cantidad, precio, total]

def mostrar_datos(nombre_usuario, empresa, cantidad, precio, total):
    """
    Muestra los datos de la ultima transaccion realizada.
    """

    print("\n--- Datos de la Transacción ---")
    print("Usuario:", nombre_usuario)
    print("Empresa:", empresa)
    print("Cantidad de acciones compradas:", cantidad)
    print("Precio por acción:", precio)
    print("Total invertido:", total)

def limpiar():
    os.system('cls')

def mostrar_total_acciones_por_usuario(usuarios: list, acciones: list) -> None:
    """
    Muestra la cantidad total de acciones adquiridas por cada usuario.
    """
    print("\n--- Cantidad total de acciones por usuario ---")

    for i in range(len(usuarios)):
        total_usuario = 0

        for j in range(len(acciones[i])):
            total_usuario = total_usuario + acciones[i][j]

        print("Usuario:", usuarios[i])
        print("Total de acciones compradas:", total_usuario)
        print("-----------------------------")

def mostrar_promedio_total_acciones_por_empresa(empresas: list, acciones: list, contador_transacciones: int) -> None:
    """
    Muestra el promedio de acciones adquiridas de cada empresa entre todos los usuarios.
    """
    print("\n--- Promedio de acciones adquiridas por empresa ---")

    for j in range(len(empresas)):
        total_empresa = 0

        for i in range(len(acciones)):
            total_empresa = total_empresa + acciones[i][j]

        if contador_transacciones > 0:
            promedio = total_empresa / contador_transacciones
        else:
            promedio = 0

        print("Empresa:", empresas[j])
        print("Promedio de acciones compradas:", promedio)
        print("-----------------------------")

def mostrar_usuarios_ordenados(usuarios: list, acciones: list, precios: list) -> None:
    """
    Muestra a los usuarios ordenados alfabéticamente de Z a A
    junto con el total invertido en las distintas empresas.
    """
    print("\n--- Usuarios ordenados de Z a A con total invertido ---")

    total_invertido = [0] * len(usuarios)

    for i in range(len(usuarios)):
        acumulador = 0
        for j in range(len(acciones[i])):
            acumulador = acumulador + (acciones[i][j] * precios[j])
        total_invertido[i] = acumulador

    for i in range(len(usuarios) - 1):
        for j in range(len(usuarios) - 1 - i):
            if usuarios[j] < usuarios[j + 1]:
                aux_usuario = usuarios[j]
                usuarios[j] = usuarios[j + 1]
                usuarios[j + 1] = aux_usuario

                aux_total = total_invertido[j]
                total_invertido[j] = total_invertido[j + 1]
                total_invertido[j + 1] = aux_total

    for i in range(len(usuarios)):
        print("Usuario:", usuarios[i])
        print("Total invertido: $", total_invertido[i])
        print("-----------------------------")

def mostrar_inversion_total_cartera(usuarios: list, acciones: list, precios: list) -> None:
    """
    Muestra la inversión total acumulada por toda la cartera de usuarios.
    """
    print("\n--- Inversión total acumulada de la cartera ---")

    inversion_total = 0

    for i in range(len(usuarios)):
        for j in range(len(acciones[i])):
            inversion_total = inversion_total + (acciones[i][j] * precios[j])

    print("Inversión total acumulada (USD):", inversion_total)