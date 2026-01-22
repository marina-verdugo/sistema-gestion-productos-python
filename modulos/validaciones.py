# =========================
# validaciones.py
# Funciones de validación
# =========================

def validar_entero(valor):
    """
    Valida si un valor puede convertirse a entero.
    """
    try:
        int(valor)
        return True
    except ValueError:
        return False


def validar_flotante(valor):
    """
    Valida si un valor puede convertirse a float.
    """
    try:
        float(valor)
        return True
    except ValueError:
        return False


def validar_texto_no_vacio(texto):
    """
    Valida que un texto no esté vacío.
    """
    return bool(texto.strip())
