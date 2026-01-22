# =========================
# entradas.py
# Funciones de entrada de datos
# =========================

def pedir_texto(mensaje):
    """
    Solicita un texto no vacío al usuario.
    """
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("❌ El texto no puede estar vacío ❌")


def pedir_numero(mensaje):
    """
    Solicita un número entero válido.
    """
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("❌ Debes ingresar un número válido ❌")


def pedir_precio(mensaje):
    """
    Solicita un precio válido (float mayor a 0).
    """
    while True:
        try:
            precio = float(input(mensaje))
            if precio > 0:
                return precio
            print("❌ El precio debe ser mayor a 0 ❌")
        except ValueError:
            print("❌ Debes ingresar un número válido ❌")


def pedir_producto():
    """
    Solicita los datos de un producto y retorna un diccionario.
    """
    print("\n--- Ingreso de nuevo producto ---")

    producto = {
        "codigo": pedir_texto("Código del producto: "),
        "nombre": pedir_texto("Nombre del producto: "),
        "precio": pedir_precio("Precio del producto: "),
        "stock": pedir_numero("Stock del producto: ")
    }

    return producto
