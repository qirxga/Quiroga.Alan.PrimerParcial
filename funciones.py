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

def normalizar_usuario(nombre: str) -> str:
    """
    Convierte el primer carácter de una cadena a mayúscula y el resto a minúsculas.
    """
    resultado = ""
    for i in range(len(nombre)):
        c = nombre[i]
        if i == 0:
            if c >= 'a' and c <= 'z':
                resultado += chr(ord(c) - 32)
            else:
                resultado += c
        else:
            if c >= 'A' and c <= 'Z':
                resultado += chr(ord(c) + 32)
            else:
                resultado += c
    return resultado

def normalizar_empresa(nombre: str) -> str:
    """
    Convierte todos los caracteres de una cadena a mayúsculas.
    """
    resultado = ""
    for i in range(len(nombre)):
        c = nombre[i]
        if c >= 'a' and c <= 'z':
            resultado += chr(ord(c) - 32)
        else:
            resultado += c
    return resultado


def comprar_acciones(usuarios: list, empresas: list, precios: list, acciones: list) -> list:
    """
    Permite registrar una transacción de compra de acciones.
    Normaliza el input del usuario y de la empresa antes de validar o usar.
    """
    usuario_ingresado = conseguir_str("Ingrese su nombre de usuario:", "Error: nombre inválido.")
    usuario_ingresado = normalizar_usuario(usuario_ingresado)

    while verificar_elemento(usuario_ingresado, usuarios) == False:
        print("Error: el usuario no existe.")
        usuario_ingresado = conseguir_str("Ingrese su nombre de usuario:", "Error: nombre inválido.")
        usuario_ingresado = normalizar_usuario(usuario_ingresado)
    
    empresa_ingresada = conseguir_str("Ingrese la acción que desea comprar:", "Error: acción inválida.")
    empresa_ingresada = normalizar_empresa(empresa_ingresada)

    while verificar_elemento(empresa_ingresada, empresas) == False:
        print("Error: la acción no existe.")
        empresa_ingresada = conseguir_str("Ingrese la acción que desea comprar:", "Error: acción inválida.")
        empresa_ingresada = normalizar_empresa(empresa_ingresada)
    
    cantidad = conseguir_float("¿Cuántas acciones desea comprar?:", "Error: cantidad inválida.", 0, 500)
    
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

    acciones[pos_usuario][pos_empresa] += cantidad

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

def ordenar_transacciones_por_usuario(transacciones: list, contador: int) -> None:
    """
    Ordena las transacciones alfabéticamente (A-Z) según el nombre del usuario.
    """
    for i in range(contador - 1):
        for j in range(contador - 1 - i):
            if transacciones[j][0] > transacciones[j + 1][0]:
                aux = transacciones[j]
                transacciones[j] = transacciones[j + 1]
                transacciones[j + 1] = aux

def mostrar_usuarios_ordenados_invertido(usuarios: list, acciones: list, precios: list) -> None:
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

def mostrar_empresa_con_mas_acciones_por_usuario(usuarios: list, empresas: list, acciones: list) -> None:
    """
    Muestra, por cada usuario, la empresa en la que compró más acciones.
    """
    print("\n--- Empresa con más acciones por usuario ---")

    for i in range(len(usuarios)):
        mayor = -1
        pos_mayor = 0

        for j in range(len(acciones[i])):
            if acciones[i][j] > mayor:
                mayor = acciones[i][j]
                pos_mayor = j

        print("Usuario:", usuarios[i])
        print("Empresa con más acciones:", empresas[pos_mayor])
        print("Cantidad de acciones:", mayor)
        print("-----------------------------")

def mostrar_accion_con_mayor_inversion(empresas: list, acciones: list, precios: list) -> None:
    """
    Muestra la acción con mayor inversión total (USD) en toda la cartera.
    """
    print("\n--- Acción con mayor inversión total (USD) ---")

    inversion_por_empresa = [0] * len(empresas)

    for j in range(len(empresas)):
        acumulador = 0
        for i in range(len(acciones)):
            acumulador = acumulador + (acciones[i][j] * precios[j])
        inversion_por_empresa[j] = acumulador

    mayor = -1
    pos_mayor = 0
    for j in range(len(empresas)):
        if inversion_por_empresa[j] > mayor:
            mayor = inversion_por_empresa[j]
            pos_mayor = j

    print("Acción con mayor inversión:", empresas[pos_mayor])
    print("Inversión total (USD):", mayor)

def mostrar_porcentaje_inversion_por_usuario(usuarios: list, acciones: list, precios: list) -> None:
    """
    Muestra el porcentaje de inversión de cada usuario respecto al total acumulado.
    """
    total_general = 0

    for i in range(len(acciones)):
        for j in range(len(acciones[0])):
            total_general += acciones[i][j] * precios[j]
    
    if total_general == 0:
        print("No se han registrado inversiones aún. No es posible calcular porcentajes.")
        return None

    for i in range(len(usuarios)):
        total_usuario = 0
        for j in range(len(acciones[0])):
            total_usuario += acciones[i][j] * precios[j]

        porcentaje = (total_usuario * 100) / total_general
        print(f"{usuarios[i]} → {(porcentaje)}% del total invertido")

def mostrar_usuarios_con_promedio_superior(usuarios: list, acciones: list, precios: list) -> None:
    """
    Muestra el listado de los usuarios cuyo promedio del total de sus inversiones
    supere el promedio del total de inversiones de toda la cartera.
    """
    total_general = 0
    totales_por_usuario = [0] * len(usuarios)

    num_empresas = len(acciones[0])

    for i in range(len(usuarios)):
        total_usuario = 0
        for j in range(num_empresas):
            inversion = acciones[i][j] * precios[j]
            total_usuario += inversion
            total_general += inversion
        totales_por_usuario[i] = total_usuario

    promedio_general = total_general / len(usuarios)
    print(f"Promedio general por usuario: {promedio_general}")
    print("Usuarios con total invertido superior al promedio:")
    for i in range(len(usuarios)):
        if totales_por_usuario[i] > promedio_general:
            print(f"{usuarios[i]} con un total de {totales_por_usuario[i]}")


def determinar_empresa_menos_recaudacion(empresas: list, acciones: list, precios: list) -> None:
    """
    Determina la empresa que menos dinero recaudó.
    """
    print("\n--- Empresa con menor recaudación total (USD) ---")

    recaudacion_por_empresa = [0] * len(empresas)

    for j in range(len(empresas)):
        acumulador = 0
        for i in range(len(acciones)):
            acumulador = acumulador + (acciones[i][j] * precios[j])
        recaudacion_por_empresa[j] = acumulador

    menor = recaudacion_por_empresa[0]
    pos_menor = 0

    for j in range(1, len(empresas)):
        if recaudacion_por_empresa[j] < menor:
            menor = recaudacion_por_empresa[j]
            pos_menor = j

    print("Empresa con menor recaudación:", empresas[pos_menor])
    print("Recaudación total (USD):", menor)

def mostrar_usuarios_con_mas_acciones_tesla(usuarios: list, empresas: list, acciones: list) -> None:
    """
    Muestra a los usuarios que tienen una cantidad de acciones de Tesla superior al promedio general,
    ordenados descendentemente según la cantidad de acciones de Tesla.
    """
    print("\n--- Usuarios con más acciones de Tesla que el promedio ---")

    pos_tesla = -1
    for j in range(len(empresas)):
        if empresas[j] == "TESLA":
            pos_tesla = j
            break

    if pos_tesla == -1:
        print("Error: no se encontró la empresa TESLA.")
        return

    total_tesla = 0
    for i in range(len(usuarios)):
        total_tesla = total_tesla + acciones[i][pos_tesla]

    if len(usuarios) > 0:
        promedio_tesla = total_tesla / len(usuarios)
    else:
        promedio_tesla = 0

    usuarios_filtrados = [""] * len(usuarios)
    acciones_filtradas = [0] * len(usuarios)
    contador = 0

    for i in range(len(usuarios)):
        if acciones[i][pos_tesla] > promedio_tesla:
            usuarios_filtrados[contador] = usuarios[i]
            acciones_filtradas[contador] = acciones[i][pos_tesla]
            contador = contador + 1

    if contador == 0:
        print("Ningún usuario supera el promedio de acciones de Tesla.")
        return

    for i in range(contador - 1):
        for j in range(contador - 1 - i):
            if acciones_filtradas[j] < acciones_filtradas[j + 1]:
                aux_acc = acciones_filtradas[j]
                acciones_filtradas[j] = acciones_filtradas[j + 1]
                acciones_filtradas[j + 1] = aux_acc

                aux_usr = usuarios_filtrados[j]
                usuarios_filtrados[j] = usuarios_filtrados[j + 1]
                usuarios_filtrados[j + 1] = aux_usr

    print(f"Promedio de acciones de Tesla: {promedio_tesla}")
    print("\nUsuarios que superan ese promedio (orden descendente):")

    for i in range(contador):
        print(f"{usuarios_filtrados[i]} → {acciones_filtradas[i]} acciones de Tesla")
