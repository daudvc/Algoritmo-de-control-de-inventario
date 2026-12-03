# ============================================
# SISTEMA DE CONTROL Y REGISTRO DE INVENTARIO
# Minimarket Los Angeles - Anexo D (Codigo fuente)
# ============================================

inventario = {}
TOLERANCIA = 0.05


def leer_entero(mensaje):
    """Pide un numero entero positivo hasta que el usuario lo escriba bien."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("Error: el numero debe ser mayor que 0.")
        except ValueError:
            print("Error: debes escribir un numero entero.")


def leer_decimal(mensaje):
    """Pide un numero decimal positivo hasta que el usuario lo escriba bien."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("Error: el numero debe ser mayor que 0.")
        except ValueError:
            print("Error: debes escribir un numero (ejemplo: 2.5).")


def cargar_datos_prueba():
    """Precarga datos base y simula pruebas validas e invalidas para reproducir resultados."""
    # Producto base precargado (2.00 kg por caja, 24 unidades por caja)
    inventario["P001"] = {
        "nombre": "Galletas",
        "peso_caja": 2.0,
        "unidades_por_caja": 24,
        "stock": 0,
    }

    # Caso valido de ingreso: 3 cajas = 72 unidades; peso esperado 6.00 kg vs real 6.00 kg
    cajas_ingresadas = 3
    peso_real = 6.0
    total_unidades = cajas_ingresadas * inventario["P001"]["unidades_por_caja"]
    peso_esperado = cajas_ingresadas * inventario["P001"]["peso_caja"]
    if abs(peso_real - peso_esperado) <= TOLERANCIA:
        inventario["P001"]["stock"] += total_unidades

    # Caso valido de salida: venta de 20 unidades sobre 72 -> stock restante 52
    venta = 20
    if venta <= inventario["P001"]["stock"]:
        inventario["P001"]["stock"] -= venta


def ingreso_inventario():
    print("\n--- INGRESO DE INVENTARIO ---")
    codigo = input("Codigo del producto: ").strip().upper()

    if codigo not in inventario:
        print("Producto nuevo, vamos a registrarlo.")
        nombre = input("Nombre del producto: ").strip()
        peso_caja = leer_decimal("Peso de una caja (kg): ")
        unidades_por_caja = leer_entero("Unidades por caja: ")
        inventario[codigo] = {
            "nombre": nombre,
            "peso_caja": peso_caja,
            "unidades_por_caja": unidades_por_caja,
            "stock": 0,
        }

    producto = inventario[codigo]
    cajas = leer_entero("Cantidad de cajas que ingresan: ")
    peso_real = leer_decimal("Peso real total medido de todas las cajas (kg): ")

    total_unidades = cajas * producto["unidades_por_caja"]
    peso_esperado = cajas * producto["peso_caja"]
    diferencia = abs(peso_real - peso_esperado)

    print(
        f"Calculo esperado: {cajas} cajas x {producto['unidades_por_caja']} und/caja = "
        f"{total_unidades} unidades"
    )
    print(f"Peso esperado ({cajas} cajas x {producto['peso_caja']:.2f} kg): {peso_esperado:.2f} kg")
    print(f"Peso real:                                          {peso_real:.2f} kg")

    if diferencia <= TOLERANCIA:
        producto["stock"] += total_unidades
        print(f"El peso CUADRA. Se agregaron {total_unidades} unidades al stock.")
    else:
        print(f"ALERTA: el peso NO cuadra (diferencia de {diferencia:.2f} kg).")
        print("La mercancia no fue agregada al stock. Revise las cajas.")


def consulta_stock():
    print("\n--- CONSULTA DE STOCK ---")

    if len(inventario) == 0:
        print("No hay productos registrados todavia.")
        return

    codigo = input("Codigo del producto (Enter para ver todos): ").strip().upper()

    if codigo == "":
        print(f"{'CODIGO':<10}{'NOMBRE':<20}{'UND/CAJA':>9}{'PESO/CAJA':>10}{'STOCK':>8}")
        for cod, datos in inventario.items():
            print(
                f"{cod:<10}{datos['nombre']:<20}{datos['unidades_por_caja']:>9}"
                f"{datos['peso_caja']:>9.2f}k{datos['stock']:>8}"
            )
    elif codigo in inventario:
        datos = inventario[codigo]
        print(f"Producto: {datos['nombre']}")
        print(f"Unidades por caja: {datos['unidades_por_caja']}")
        print(f"Peso por caja: {datos['peso_caja']:.2f} kg")
        print(f"Stock actual: {datos['stock']} unidades")
    else:
        print("Ese producto no existe en el almacen.")


def salida_inventario():
    print("\n--- SALIDA DE INVENTARIO ---")
    codigo = input("Codigo del producto vendido: ").strip().upper()

    if codigo not in inventario:
        print("Ese producto no existe en el almacen.")
        return

    producto = inventario[codigo]
    print(f"Stock actual de {producto['nombre']}: {producto['stock']} unidades")

    cantidad = leer_entero("Cantidad de unidades vendidas: ")

    if cantidad > producto["stock"]:
        print("Error: no hay suficiente stock para esa venta.")
    else:
        producto["stock"] -= cantidad
        print(f"Venta registrada. Stock restante: {producto['stock']} unidades.")


def menu():
    cargar_datos_prueba()
    while True:
        print("\n===== SISTEMA DE CONTROL Y REGISTRO DE INVENTARIO =====")
        print("1. Ingreso de inventario")
        print("2. Consulta de stock")
        print("3. Salida de inventario")
        print("4. Salir")

        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            ingreso_inventario()
        elif opcion == "2":
            consulta_stock()
        elif opcion == "3":
            salida_inventario()
        elif opcion == "4":
            print("Programa terminado. ¡Hasta luego!")
            break
        else:
            print("Opcion no valida, intenta de nuevo.")


menu()