# Informe de Validación del Sistema

## 1. Checklist de Requerimientos
| Requerimiento                              | Estado |
|--------------------------------------------|--------|
| Menú interactivo por consola               | Cumple |
| Crear producto                             | Cumple |
| Listar productos                           | Cumple |
| Buscar producto                            | Cumple |
| Actualizar producto                        | Cumple |
| Eliminar producto                          | Cumple |
| Validación de entradas (precio y cantidad) | Cumple |
| Manejo de errores con try/except           | Cumple |
| Uso de módulos                             | Cumple |
| Función recursiva                          | Cumple |
| Datos de prueba (CSV)                      | Cumple |
| Informe de validación                      | Cumple |

---

## 2. Evidencias (Capturas de Pantalla)

### 2.1 Ejecución del programa
- Captura mostrando el menú principal al iniciar el sistema.

### 2.2 Creación de producto
- Captura creando un producto correctamente.

### 2.3 Error controlado
- Captura ingresando un valor no numérico en precio o cantidad.
- Se muestra mensaje de error sin que el programa se caiga.

### 2.4 Listado de productos
- Captura mostrando los productos cargados desde el archivo CSV.

### 2.5 Eliminación de producto
- Captura eliminando un producto por ID.

*(Las capturas se adjuntan como evidencia visual del correcto funcionamiento del sistema.)*

---

## 3. Análisis y Conclusión

Durante el desarrollo del sistema se mejoró la estructura del código utilizando módulos para separar responsabilidades, lo que permitió un código más ordenado y mantenible.
Se optimizó la validación de datos de entrada mediante el uso de bloques try/except, evitando que el programa se detuviera ante errores del usuario.
Uno de los principales desafíos fue el manejo de errores de sintaxis e indentación, los cuales se resolvieron revisando cuidadosamente la estructura del código y aplicando buenas prácticas de Python.
Además, se implementó una función recursiva para cumplir con los requerimientos del proyecto y se utilizaron archivos CSV para simular datos reales, lo que permitió validar el funcionamiento del sistema de forma más completa.
En conclusión, el sistema cumple con todos los requerimientos solicitados y funciona correctamente según las pruebas realizadas.
