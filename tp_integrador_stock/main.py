import cargar_herramientas as fn_1
import visualizar_inventario as fn_2
import consulta_stock as fn_3
import reporte_agotados as fn_4
import alta_nuevo_producto as fn_5
import venta_ingreso_stock as fn_6
def main():
    inventario = []
    print("\n")
    print("==== CONTROL DE STOCK ====\n")
    while True:
        print("\n")
        print("1. Cargar inventario inicial")
        print("2. Visualizar inventario")
        print("3. Consulta stock")
        print("4. Reporte agotados")
        print("5. Alta nuevo producto")
        print("6. Actualización de stock (venta/ingreso)")
        print("7. Salir")
        print("\n")
        try:
            try:
                opcion_usuario = int(input("Ingrese una opción del menu:  "))
            except ValueError:
                raise ValueError("Debe ingresar un número")
            
            print("\n")

            if opcion_usuario < 1 or opcion_usuario > 7:
                raise ValueError("Opción fuera de rango (1 a 7).")
            
            # estructura de selección de opciones 
            match opcion_usuario:
                case 1:
                    fn_1.cargar_herramientas(inventario)
                case 2:
                    fn_2.visualizar_inventario(inventario)
                case 3:
                    fn_3.consulta_stock(inventario)
                case 4:
                    fn_4.reporte_agotados(inventario)
                case 5:
                    fn_5.alta_nuevo_producto(inventario)
                case 6:
                    fn_6.venta_ingreso_stock(inventario)
                case 7:
                    print("Has elegido salir\n")
                    break
                case _:
                    pass
            
            
        except ValueError as error:
            print(f"Error: {error}. Intente nuevamente \n")

main()