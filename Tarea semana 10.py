import os
import json
from datetime import datetime

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_inventario()
    
    def cargar_inventario(self):
        """Carga el inventario desde el archivo al iniciar el programa"""
        try:
            if os.path.exists(self.archivo):
                with open(self.archivo, 'r') as f:
                    self.productos = json.load(f)
                print(f"✓ Inventario cargado correctamente desde {self.archivo}")
            else:
                print(f"⚠ Archivo {self.archivo} no encontrado. Se creará uno nuevo.")
                self.guardar_inventario()
        except PermissionError:
            print("✗ Error: Permiso denegado para leer el archivo.")
        except FileNotFoundError:
            print("✗ Error: Archivo no encontrado.")
        except json.JSONDecodeError:
            print("✗ Error: Archivo de inventario corrupto.")
    
    def guardar_inventario(self):
        """Guarda los cambios del inventario en el archivo"""
        try:
            with open(self.archivo, 'w') as f:
                json.dump(self.productos, f, indent=2)
            print(f"✓ Inventario guardado exitosamente en {self.archivo}")
        except PermissionError:
            print("✗ Error: Permiso denegado para escribir el archivo.")
        except Exception as e:
            print(f"✗ Error al guardar: {e}")
    
    def agregar_producto(self, nombre, cantidad, precio):
        """Añade un nuevo producto al inventario"""
        try:
            producto = {
                "nombre": nombre,
                "cantidad": cantidad,
                "precio": precio,
                "fecha_agregado": datetime.now().isoformat()
            }
            self.productos.append(producto)
            print(f"✓ Producto '{nombre}' añadido exitosamente.")
            self.guardar_inventario()
        except Exception as e:
            print(f"✗ Error al añadir producto: {e}")
    
    def actualizar_producto(self, nombre, cantidad=None, precio=None):
        """Actualiza un producto existente"""
        try:
            for producto in self.productos:
                if producto["nombre"].lower() == nombre.lower():
                    if cantidad is not None:
                        producto["cantidad"] = cantidad
                    if precio is not None:
                        producto["precio"] = precio
                    print(f"✓ Producto '{nombre}' actualizado exitosamente.")
                    self.guardar_inventario()
                    return
            print(f"✗ Producto '{nombre}' no encontrado.")
        except Exception as e:
            print(f"✗ Error al actualizar producto: {e}")
    
    def eliminar_producto(self, nombre):
        """Elimina un producto del inventario"""
        try:
            for i, producto in enumerate(self.productos):
                if producto["nombre"].lower() == nombre.lower():
                    self.productos.pop(i)
                    print(f"✓ Producto '{nombre}' eliminado exitosamente.")
                    self.guardar_inventario()
                    return
            print(f"✗ Producto '{nombre}' no encontrado.")
        except Exception as e:
            print(f"✗ Error al eliminar producto: {e}")
    
    def listar_productos(self):
        """Muestra todos los productos del inventario"""
        if not self.productos:
            print("El inventario está vacío.")
            return
        print("\n--- INVENTARIO ---")
        for i, producto in enumerate(self.productos, 1):
            print(f"{i}. {producto['nombre']} - Cantidad: {producto['cantidad']}, Precio: ${producto['precio']}")
        print()

def menu_principal():
    """Interfaz de usuario en consola"""
    inventario = Inventario()
    
    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Listar productos")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            inventario.listar_productos()
        elif opcion == "2":
            nombre = input("Nombre del producto: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inventario.agregar_producto(nombre, cantidad, precio)
        elif opcion == "3":
            nombre = input("Nombre del producto a actualizar: ")
            cantidad = input("Nueva cantidad (enter para omitir): ")
            precio = input("Nuevo precio (enter para omitir): ")
            inventario.actualizar_producto(nombre, 
                                          int(cantidad) if cantidad else None,
                                          float(precio) if precio else None)
        elif opcion == "4":
            nombre = input("Nombre del producto a eliminar: ")
            inventario.eliminar_producto(nombre)
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("✗ Opción no válida.")

if __name__ == "__main__":
    menu_principal()1