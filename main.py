from funciones import *

usuarios = [
    "lunatico_pixel", "sombra_cristal", "ecoerrante", "navefantasma", "bytesdelabahia", "tintaenelviento", "relojoxidado", "miradacodificada", "circuitoazul", "fuego_niebla", "teclaerrante", "nebulosa_urbana", "sueño_binario", "saltofantasma", "claveoculta"
]

for i in range(len(usuarios)):
    usuarios[i] = normalizar_usuario(usuarios[i])

empresas = [
    "Apple", "Tesla", "NVIDIA"
]

for j in range(len(empresas)):
    empresas[j] = normalizar_empresa(empresas[j])

precios = [[10.41, 7.71, 8.50]]

matriz_acciones = crear_matriz(len(usuarios), len(empresas), 0)

bandera_usuario = False

max_transacciones = 100
transacciones = crear_matriz(max_transacciones, 5, "")
contador_transacciones = 0

menu = True
while menu:
    print("\n--- Menú Principal ---")
    print("1. Registrar una transacción")
    print("2. Visualizar todos los datos")
    print("3. Consultas")
    print("4. Salir")
    
    opcion = input("Seleccione una opción (1-4): ")
    
    if opcion == "1":
        usuario, empresa, cantidad, precio, total = comprar_acciones(usuarios, empresas, precios[0], matriz_acciones)
        if usuario:
            bandera_usuario = True
            transacciones[contador_transacciones][0] = usuario
            transacciones[contador_transacciones][1] = empresa
            transacciones[contador_transacciones][2] = cantidad
            transacciones[contador_transacciones][3] = precio
            transacciones[contador_transacciones][4] = total
            contador_transacciones += 1
        limpiar()
    elif opcion == "2":
        limpiar()
        if bandera_usuario == False:
            print("No hay datos para mostrar.")
        else:
            ordenar_transacciones_por_usuario(transacciones, contador_transacciones)
            
            print("\n--- Todas las transacciones registradas ---")
            for i in range(contador_transacciones):
                nombre_usuario = transacciones[i][0]
                empresa = transacciones[i][1]
                cantidad = transacciones[i][2]
                precio = transacciones[i][3]
                total = transacciones[i][4]
                mostrar_datos(nombre_usuario, empresa, cantidad, precio, total)
    elif opcion == "3":
        limpiar()
        abierto = True
        while abierto == True:
            print("\n--- Consultas ---")
            print("1. Cantidad total de acciones adquiridas por usuario.")
            print("2. Promedio de acciones adquiridas de cada empresa entre todos los usuarios")
            print("3. Usuarios ordenados alfabéticamente de la Z-A junto con el total invertido en las distintas empresas.")
            print("4. Inversión total acumulada por toda la cartera de usuarios")
            print("5. Por cada usuario, la empresa en la que compró más acciones.")
            print("6. Acción con mayor inversión total (USD) en toda la cartera.")
            print("7. Porcentaje de inversión por usuario respecto a la inversión total acumulada.")
            print("8. Listado de los usuarios cuyo promedio del total de sus inversiones supere el promedio del total de inversiones de toda la cartera.")
            print("9. Determinar la empresa que menos dinero recaudó.")
            print("10. mostrar_usuarios_con_mas_acciones_tesla")
            print("11. Salir")
            
            opcion = input("Seleccione una opción (1-9): ")
            
            if opcion == "1":
                mostrar_total_acciones_por_usuario(usuarios, matriz_acciones)
            elif opcion == "2":
                mostrar_promedio_total_acciones_por_empresa(empresas, matriz_acciones, contador_transacciones)
            elif opcion == "3":
                mostrar_usuarios_ordenados_invertido(usuarios, matriz_acciones, precios[0])
            elif opcion == "4":
                mostrar_inversion_total_cartera(usuarios, matriz_acciones, precios[0])
            elif opcion == "5":
                mostrar_empresa_con_mas_acciones_por_usuario(usuarios, empresas, matriz_acciones)
            elif opcion == "6":
                mostrar_accion_con_mayor_inversion(empresas, matriz_acciones, precios[0])
            elif opcion == "7":
                mostrar_porcentaje_inversion_por_usuario(usuarios, matriz_acciones, precios[0])
            elif opcion == "8":
                mostrar_usuarios_con_promedio_superior(usuarios, matriz_acciones, precios[0])
            elif opcion == "9":
                determinar_empresa_menos_recaudacion(empresas, matriz_acciones, precios[0])
            elif opcion == "10":
                mostrar_usuarios_con_mas_acciones_tesla(usuarios, empresas, matriz_acciones)
            elif opcion == "11":
                abierto = False
                print("Saliendo del submenú de consultas.")
            else:
                print("Opción no válida. Por favor, intente de nuevo.")
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Por favor, intente de nuevo.")
