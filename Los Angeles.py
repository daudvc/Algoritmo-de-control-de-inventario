# ============================================
# SISTEMA DE CONTROL Y REGISTRO DE INVENTARIO
# Funciones: 1) Ingreso  2) Consulta de stock  3) Salida
# ============================================

# Diccionario donde se guardan los productos.
# Estructura:
# codigo -> {"nombre": ..., "peso_caja": ..., "unidades_por_caja": ..., "stock": ...}
inventario = {}

# Diferencia de peso permitida (en kg) para decir que "cuadra"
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


# --------------------------------------------
# FUNCION 1: INGRESO DE INVENTARIO
# --------------------------------------------
def ingreso_inventario():
    print("\n--- INGRESO DE INVENTARIO ---")
    codigo = input("Codigo del producto: ").strip().upper()

    # Si el producto no existe, se registra por primera vez con su peso y unidades por caja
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

    # Verificacion de peso usando los datos ya registrados del producto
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


# --------------------------------------------
# FUNCION 2: CONSULTA DE STOCK
# --------------------------------------------
def consulta_stock():
    print("\n--- CONSULTA DE STOCK ---")

    if len(inventario) == 0:
        print("No hay productos registrados todavia.")
        return

    codigo = input("Codigo del producto (Enter para ver todos): ").strip().upper()

    if codigo == "":
        # Mostrar todos los productos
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


# --------------------------------------------
# FUNCION 3: SALIDA DE INVENTARIO
# --------------------------------------------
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


# --------------------------------------------
# PROGRAMA PRINCIPAL (MENU)
# --------------------------------------------
def menu():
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