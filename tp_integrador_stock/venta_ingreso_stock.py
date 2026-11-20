def pedir_unidades():
    try:
        unidades = int(input("Unidades del movimiento: "))
    except ValueError:
        raise ValueError("Las unidades deben ser un número entero.")

    if unidades <= 0:
        raise ValueError("Las unidades deben ser mayores que 0.")

    return unidades



def venta_ingreso_stock(inventario):
    # debe ingresar reposición de mercaderia
    # debe disminuir stock por venta
    # no retorna nada. Actualiza lista de argumento inventario

    #verificamos si inventario tiene algo
    if(not len(inventario)):
        print("No se tiene ningun elemento en la lista.")
        return
    
    try:

        print("===== VENTA/INGRESO DE STOCK =====")        

        nombre_ingresado = input("Ingresa nombre de la herramienta: ")

        if not len(nombre_ingresado):
            raise ValueError("No has ingresado ninún nombre")


        # vamos a colocar en lower y sacar espacios con strip() ya que todo ingreso esta realizado asi.
        nombre_ingresado = nombre_ingresado.strip().lower()


        # buscamos la herramienta solo si la encuentra avanzamos.
        producto = None
        for itm in inventario:
            if nombre_ingresado.lower() == itm["herramienta"].lower():
                producto = itm

        
        if producto == None:  raise ValueError(f"La herramienta {nombre_ingresado} no existe")
        
        # aqui empezaremos el menu de operaciones
        print("==== INGRESE TIPO DE OPERACIÓN ====")
        print("1: VENTA")
        print("2: INGRESO\n")
        # todas las opciones se validan
        
        try:
            opcion_usuario = int(input("Ingrese su selección: "))
        except ValueError:
            raise ValueError("Debe ser un número entero.")

        if not opcion_usuario == 1 and not opcion_usuario == 2:
            raise ValueError("Opción inválida.")

        match opcion_usuario:
            case 1:
                if  producto["cantidad"] == 0:
                    raise ValueError("No hay stock suficiente")

                unidades_vendidas = pedir_unidades()


                if unidades_vendidas > producto["cantidad"]:
                    raise ValueError(f"Supera el stock de {producto["herramienta"]}. Stock: {producto["cantidad"]} ")

                producto["cantidad"] -= unidades_vendidas

                print(f"Registrado venta de {producto["herramienta"]} cantidad: {unidades_vendidas}. Stock: {producto["cantidad"]}")

            case 2:
                unidades_ingreso = pedir_unidades()


                unidades_ingreso = int(unidades_ingreso)

                if unidades_ingreso <= 0:
                    raise ValueError("Las unidades de ingreso no puede ser 0 o negativos.")

                producto["cantidad"] += unidades_ingreso

                print(f"Registrado ingreso stock: item {producto["herramienta"]} cantidad ingresada: {unidades_ingreso}. Stock actual: {producto["cantidad"]}")



    except ValueError as err:
        print(f"Error: {err}")
