#comenzamos importando los módulos sqlite3 y colorama

import sqlite3
from colorama import init, Fore

#inicializamos colorama

init(autoreset=True)

# -----------------------
# 1) Crear la tabla
# -----------------------
def crear_tabla():

# A continuación de la definición de cada función, implementaremos "try"
# y estableceremos la conexión a la base de datos.
# Luego, continuaremos creando el "cursor" que ejecutaremos con "execute"
# para trabajar sobre la tabla y en cada función específica.
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos_TCG (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
        """)
        conexion.commit() #siempre conexion.commit() para guardar los cambios
    except Exception as e:
        print(Fore.RED + f"❌ Error al crear la tabla: {e}")
    finally:
        conexion.close()
# Nos aseguraremos al final de todas las funciones con el "except"
# y el "finally" para cerrar el bloque "try" y evitar errores.

""" Incluyo en este caso una función auxiliar de mostrar_producto
ya que se estará repitiendo en varias funciones y ayuda a que una de las
funciones más importantes del programa esté siempre presente.
----------------------- """

def mostrar_producto(producto):
    print(Fore.CYAN + f"ID: {producto[0]}")
    print(f"Nombre: {producto[1]}")
    print(f"Descripción: {producto[2]}")
    print(f"Cantidad: {producto[3]}")
    print(f"Precio: ${producto[4]:.2f}")
    print(f"Categoría: {producto[5]}")

# -----------------------
# 2) Registrar producto
# -----------------------
def registrar_producto():
    
    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        #se dará inicio a los condicionales "if" acompañados
        #por un "not" para descartar errores desde el principio y que
        #la ejecución final sea sólida y concreta.
        print(Fore.RED + "❌ El nombre no puede estar vacío.")
        return
    
    """ 
    Elegimos usar la sentencia "RETURN" para que el bloque de código nos
    "devuelva" los resultados solicitados y podamos utilizarlos
    a lo largo de todo el programa.
    """

    descripcion = input("Descripción del producto: ").strip()

    cantidad_str = input("Cantidad disponible: ").strip()
    if not cantidad_str.isdigit():
        print(Fore.RED + "❌ La cantidad debe ser un número entero.")
        return
    cantidad = int(cantidad_str)

    precio_str = input("Precio del producto: ").strip()
    try:
        precio = float(precio_str)
    except ValueError:
        print(Fore.RED + "❌ El precio debe ser un número.")
        return

    categoria = input("Categoría del producto: ").strip()
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor() #colocamos aquí la conexión y el cursor para optimizar utilización de memoria
        cursor.execute("""
            INSERT INTO productos_TCG (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))
        conexion.commit()
        print(Fore.GREEN + "✅ Producto registrado exitosamente.")
    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 3) Visualizar productos
# -----------------------
def visualizar_productos():
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos_TCG")
        productos = cursor.fetchall() #fetchall() buscará TODOS los productos
        if productos:
            print(Fore.CYAN + "\n📦 Lista de productos:")
            for producto in productos:
                mostrar_producto(producto) 
                #aquí podemos ver la importancia de la función auxiliar
                #introducida al principio
        else:
            print(Fore.YELLOW + "⚠️ No hay productos registrados.")
    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 4) Buscar producto
# -----------------------
def buscar_producto():
    print(Fore.CYAN + "\n🔍 Buscar por:")
    print("1. ID")
    print("2. Nombre")
    print("3. Categoría")
    opcion = input("Opción (1-3): ").strip()

    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()

        if opcion == "1":
            id_str = input("Ingrese el ID: ").strip()
            if not id_str.isdigit(): #isdigit() para asegurarnos que sea un número
                print(Fore.RED + "❌ Debe ser un número.")
                conexion.close()
                return
            
            cursor.execute("SELECT * FROM productos_TCG WHERE id = ?", (int(id_str),))
        elif opcion == "2":
            nombre = input("Ingrese el nombre o parte: ").strip()
            cursor.execute("SELECT * FROM productos_TCG WHERE nombre LIKE ?", ('%' + nombre + '%',))
        elif opcion == "3":
            categoria = input("Ingrese la categoría: ").strip()
            cursor.execute("SELECT * FROM productos_TCG WHERE categoria LIKE ?", ('%' + categoria + '%',))
        else:
            print(Fore.RED + "❌ Opción inválida.")
            conexion.close()
            return

        resultados = cursor.fetchall()
        if resultados:
            for producto in resultados:
                mostrar_producto(producto)
        else:
            print(Fore.YELLOW + "⚠️ No se encontraron resultados.")
    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 5) Actualizar producto
# -----------------------
def actualizar_producto():
            
    id_str = input("Ingrese el ID del producto: ").strip()
    if not id_str.isdigit():
        print(Fore.RED + "❌ ID inválido.")
        return
    id_producto = int(id_str) #con int formateamos el ID como número entero
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos_TCG WHERE id = ?", (id_producto,))
        producto = cursor.fetchone() #fetchone() buscará UN producto

        if not producto:
            print(Fore.YELLOW + "⚠️ Producto no encontrado.")
            return

        mostrar_producto(producto)

        nombre = input("Nuevo nombre (enter para mantener): ").strip() or producto[1]
        descripcion = input("Nueva descripción: ").strip() or producto[2]
        cantidad = input("Nueva cantidad: ").strip()
        precio = input("Nuevo precio: ").strip()
        categoria = input("Nueva categoría: ").strip() or producto[5]

        cantidad = int(cantidad) if cantidad.isdigit() else producto[3]
        precio = float(precio) if precio else producto[4]
#cada número entre corchetes[] le indica al programa 
#sobre qué campo de la tabla debe proceder
    
        cursor.execute("""
            UPDATE productos_TCG
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?
        """, (nombre, descripcion, cantidad, precio, categoria, id_producto))
        conexion.commit()
        print(Fore.GREEN + "✅ Producto actualizado.")
    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 6) Eliminar producto
# -----------------------
def eliminar_producto():
    
    id_str = input("ID del producto a eliminar: ").strip()
    if not id_str.isdigit():
        print(Fore.RED + "❌ Debe ser un número.")
        return

    id_producto = int(id_str)
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos_TCG WHERE id = ?", (id_producto,))
        producto = cursor.fetchone()

        if not producto:
            print(Fore.YELLOW + "⚠️ Producto no encontrado.")
            return

        mostrar_producto(producto)
        confirmacion = input("¿Confirmar eliminación? (s/n): ").strip().lower()
        if confirmacion == "s":
            cursor.execute("DELETE FROM productos_TCG WHERE id = ?", (id_producto,))
            conexion.commit()
            print(Fore.GREEN + "✅ Producto eliminado.")
        else:
            print(Fore.YELLOW + "❕ Cancelado.")
    
    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 7) Reporte stock bajo
# -----------------------
def reporte_stock_bajo():
    
    limite_str = input("Mostrar productos con stock menor o igual a: ").strip()
    if not limite_str.isdigit():
        print(Fore.RED + "❌ Debe ser un número.")
        return
    limite = int(limite_str)
    try:
        conexion = sqlite3.connect("inventario2.0.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos_TCG WHERE cantidad <= ?", (limite,))
        productos = cursor.fetchall()
        if productos:
            for producto in productos:
                mostrar_producto(producto)
        else:
            print(Fore.YELLOW + "⚠️ No hay productos con stock bajo.")

    except Exception as e:
        print(Fore.RED + f"❌ Error: {e}")
    finally:
        conexion.close()

# -----------------------
# 8) Menú principal
# -----------------------
def menu():
    while True:
#bucle "While" para recorrer el menú
        print(Fore.MAGENTA + "\n=== MENÚ PRINCIPAL ===")
        print("1. Registrar producto")
        print("2. Visualizar productos")
        print("3. Buscar producto")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Reporte de stock bajo")
        print("7. Salir")
#bloque de condicionales if + elif para dar las opciones al usuario
#else para los casos de opciones inválidas
#y con break "rompemos" el bucle para salir del programa
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            visualizar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            actualizar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            reporte_stock_bajo()
        elif opcion == "7":
            print(Fore.CYAN + "👋 Saliendo del programa.")
            break
        else:
            print(Fore.RED + "❌ Opción inválida.")

# -----------------------
# Llamamos a las funciones para incializar la ejecución del programa
# -----------------------
crear_tabla()
menu()
