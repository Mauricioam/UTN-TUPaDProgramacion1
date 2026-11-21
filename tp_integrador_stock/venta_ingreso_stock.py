import fn_validaciones as fn_validar


def venta_ingreso_stock(inventario):
    # Venta: disminuye el stock. Ingreso: aumenta el stock (reposición).
    # No retorna nada: modifica directamente la lista inventario.

    # 1. Sin herramientas cargadas (caso informativo)
    if not len(inventario):
        print("Todavía no hay herramientas cargadas.")
        return

    print("===== VENTA/INGRESO DE STOCK =====")

    # 2. Pedir y validar el nombre (strip antes de comprobar si está vacío)
    nombre_ingresado = input("Ingresa nombre de la herramienta: ").strip()

    if not len(nombre_ingresado):
        raise ValueError("No has ingresado ningún nombre.")

    # 3. Comprobar que la herramienta exista (caso informativo)
    producto = None
    for itm in inventario:
        if nombre_ingresado.lower() == itm["herramienta"].lower():
            producto = itm
            break

    if producto is None:
        print(f"La herramienta '{nombre_ingresado}' no existe.")
        return

    # 4. Tipo de movimiento: solo 1 o 2, comparado como texto
    print("==== INGRESE TIPO DE OPERACIÓN ====")
    print("1: VENTA")
    print("2: INGRESO\n")

    tipo = input("Ingrese su selección: ").strip()

    if tipo != "1" and tipo != "2":
        print("Tipo de movimiento inválido. Elija 1 (venta) o 2 (ingreso).")
        return

    # 5, 6 y 7. Unidades, stock suficiente y modificación del stock
    match tipo:
        case "1":
            unidades_vendidas = fn_validar.pedir_unidades("Ingresar unidades vendidas: ")

            if unidades_vendidas > producto["cantidad"]:
                raise ValueError(
                    f"Supera el stock de {producto['herramienta']}. Stock: {producto['cantidad']}"
                )

            producto["cantidad"] -= unidades_vendidas
            print(f"Registrado venta de {producto['herramienta']} cantidad: {unidades_vendidas}. Stock: {producto['cantidad']}")

        case "2":
            unidades_ingreso = fn_validar.pedir_unidades("Ingresar unidades de ingreso: ")

            producto["cantidad"] += unidades_ingreso
            print(f"Registrado ingreso de {producto['herramienta']} cantidad: {unidades_ingreso}. Stock actual: {producto['cantidad']}")