def reporte_agotados(inventario):
    print("===== REPORTE DE AGOTADOS ======\n")

    # reporta de herramientas que tienen cantidad 0
    if not len(inventario):
        print("No se tiene ningun elemento en la lista.")
        return
    hay_agotados = False
    
    for item in inventario:
        if item["cantidad"] == 0:
            print(f"{item["herramienta"]}\n")
            hay_agotados = True

    if not hay_agotados:
        print("Sin items agotados")
    
            
