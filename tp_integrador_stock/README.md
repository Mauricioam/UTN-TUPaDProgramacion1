# Sistema de Control de Inventario

Trabajo Práctico Integrador de Programación 1
Tecnicatura Universitaria en Programación a Distancia

**Estudiante:** Mauricio Murdoch
**Comisión:** 26

## Descripción

Programa de consola en Python que controla el inventario de una ferretería.
Permite cargar herramientas con su stock, consultarlas, detectar las agotadas,
dar de alta productos nuevos y registrar ventas e ingresos de mercadería.
Los datos se guardan en memoria y se pierden al cerrar el programa.

## Enlaces

- 🎥 **Video demostrativo:** https://youtu.be/7HKCPJGjpFA
- 📚 **Documentación (informe PDF):** [Informe_Apellido_Nombre_P1.pdf](Informe_Apellido_Nombre_P1.pdf)

## Requisitos

- Python 3.12 o superior

## Cómo ejecutarlo

Desde la carpeta del proyecto:

```bash
python main.py
```

## Menú

| Opción | Función                                                |
| ------ | ------------------------------------------------------ |
| 1      | Cargar herramientas con stock inicial (carga múltiple) |
| 2      | Visualizar inventario                                  |
| 3      | Consultar stock de una herramienta                     |
| 4      | Reporte de agotados                                    |
| 5      | Alta de nuevo producto                                 |
| 6      | Actualizar stock (venta / ingreso)                     |
| 7      | Salir                                                  |

## Estructura del proyecto

| Archivo                    | Contenido                                            |
| -------------------------- | ---------------------------------------------------- |
| `main.py`                  | Punto de entrada: menú principal y manejo de errores |
| `cargar_herramientas.py`   | Opción 1                                             |
| `visualizar_inventario.py` | Opción 2                                             |
| `consulta_stock.py`        | Opción 3                                             |
| `reporte_agotados.py`      | Opción 4                                             |
| `alta_nuevo_producto.py`   | Opción 5                                             |
| `venta_ingreso_stock.py`   | Opción 6                                             |
| `fn_validaciones.py`       | Función `pedir_unidades`, usada por la opción 6      |
