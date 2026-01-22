# =========================
# operaciones.py
# Gestión de productos y estructuras de datos
# =========================

# Lista de productos (lista de diccionarios)
productos = []

# Set para evitar códigos duplicados
codigos_registrados = set()

# Tupla de categorías (inmutable)
CATEGORIAS = ("Tecnología", "Hogar", "Alimentos", "Otros")


def agregar_producto(producto):
    """
    Agrega un producto a la lista si el código no está duplicado.
    """
    codigo = producto["codigo"]

    if codigo in codigos_registrados:
        print("❌ El código del producto ya existe ❌")
        return

    productos.append(producto)
    codigos_registrados.add(codigo)
    print("✅ Producto agregado correctamente")


def listar_producto():
    """
    Lista todos los productos registrados.
    """
    if not productos:
        print("⚠️ No hay productos registrados")
        return

    print("\n📦 LISTA DE PRODUCTOS 📦")
    for producto in productos:
        print(
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Precio: ${producto['precio']} | "
            f"Stock: {producto['stock']}"
        )


def buscar_producto():
    """
    Busca un producto por su código.
    """
    codigo = input("Ingrese el código del producto a buscar: ")

    for producto in productos:
        if producto["codigo"] == codigo:
            print("✅ Producto encontrado:")
            print(producto)
            return

    print("❌ Producto no encontrado ❌")


def actualizar_producto():
    """
    Actualiza el precio y stock de un producto.
    """
    codigo = input("Código del producto a actualizar: ")

    for producto in productos:
        if producto["codigo"] == codigo:
            try:
                producto["precio"] = float(input("Nuevo precio: "))
                producto["stock"] = int(input("Nuevo stock: "))
                print("✅ Producto actualizado")
            except ValueError:
                print("❌ Datos inválidos ❌")
            return

    print("❌ Producto no encontrado ❌")


def eliminar_producto():
    """
    Elimina un producto por su código.
    """
    codigo = input("Código del producto a eliminar: ")

    for producto in productos:
        if producto["codigo"] == codigo:
            productos.remove(producto)
            codigos_registrados.remove(codigo)
            print("🗑️ Producto eliminado")
            return

    print("❌ Producto no encontrado ❌")


def cargar_productos_desde_csv(ruta):
    """
    Simula carga inicial de productos (placeholder).
    """
    print("📂 Carga inicial de productos completada")
