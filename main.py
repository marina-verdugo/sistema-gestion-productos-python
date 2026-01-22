# =========================
# main.py
# Proyecto Módulo 3 - Sistema de gestión de productos
# =========================

from modulos.entradas import pedir_producto
from modulos.operaciones import (
    agregar_producto,
    listar_producto,
    buscar_producto,
    actualizar_producto,
    eliminar_producto,
    cargar_productos_desde_csv
)

# =========================
# MENÚ PRINCIPAL
# =========================
def mostrar_menu():
    print("\n===== MENÚ DE OPCIONES =====")
    print("1. Crear producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")

# =========================
# FUNCIÓN PRINCIPAL
# =========================
def main():
    # Carga inicial de datos
    cargar_productos_desde_csv("data/datos_prueba.csv")

    while True:
        mostrar_menu()

        try:
            opcion = int(input("Seleccione una opción (1-6): "))
        except ValueError:
            print("❌ Debes ingresar un número ❌")
            continue

        if opcion == 1:
            producto = pedir_producto()
            agregar_producto(producto)

        elif opcion == 2:
            listar_producto()

        elif opcion == 3:
            buscar_producto()

        elif opcion == 4:
            actualizar_producto()

        elif opcion == 5:
            eliminar_producto()

        elif opcion == 6:
            print("👋 Saliendo del sistema...")
            break

        else:
            print("❌ Opción no válida ❌")
            continue

# =========================
# EJECUCIÓN DEL PROGRAMA
# =========================
if __name__ == "__main__":
    main()

