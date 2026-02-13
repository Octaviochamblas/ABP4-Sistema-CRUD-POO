import os

from servicios.clientes_servicios import ClientesServicios
from servicios.productos_servicios import ProductosServicios
from servicios.trabajadores_servicios import TrabajadoresServicios

from menu_cliente import menu_clientes
from menu_producto import menu_productos
from menu_trabajador import menu_trabajadores


def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    ruta_clientes = os.path.join(BASE_DIR, "base_datos", "clientes.json")
    ruta_productos = os.path.join(BASE_DIR, "base_datos", "productos.json")
    ruta_trabajadores = os.path.join(BASE_DIR, "base_datos", "trabajadores.json")

    clientes_srv = ClientesServicios(ruta_clientes)
    productos_srv = ProductosServicios(ruta_productos)
    trabajadores_srv = TrabajadoresServicios(ruta_trabajadores)

    while True:
        print("\n=== SISTEMA ===")
        print("1) Clientes")
        print("2) Productos")
        print("3) Trabajadores")
        print("0) Salir")

        op = input("Opción: ").strip()

        if op == "1":
            menu_clientes(clientes_srv)
        elif op == "2":
            menu_productos(productos_srv)
        elif op == "3":
            menu_trabajadores(trabajadores_srv)
        elif op == "0":
            print("Chao 👋")
            break
        else:
            print("❌ Opción inválida.")


if __name__ == "__main__":
    main()
