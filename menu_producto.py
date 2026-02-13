from servicios.productos_servicios import ProductosServicios
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError

def pedir_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("❌ Debe ser un número.")


def menu_productos(servicio: ProductosServicios):
    while True:
        print("\n=== MENÚ PRODUCTOS ===")
        print("1) Agregar producto")
        print("2) Listar productos")
        print("3) Editar producto")
        print("4) Eliminar producto")
        print("5) Buscar producto")
        print("0) Volver")

        op = input("Opción: ").strip()

        try:
            if op == "1":
                nombre = input("Nombre: ")
                precio = input("Precio: ")
                p = servicio.crear_producto(nombre, precio)
                precio_str = f"${p.precio:,.2f}"

                print("\n✅ Producto agregado correctamente")
                print("┌" + "─"*44 + "┐")
                print(f"│ ID     : {p.producto_id:<34}│")
                print(f"│ Nombre : {p.nombre:<34}│")
                print(f"│ Precio : {precio_str:<34}│")
                print("└" + "─"*44 + "┘")
                print(f"📦 Total productos registrados: {servicio.total_productos()}")

            elif op == "2":
                productos = servicio.listar()
                if not productos:
                    print("(sin productos)")
                else:
                    print("\n{:<6} {:<25} {:>12}".format("ID", "NOMBRE", "PRECIO"))
                    print("-" * 50)
                    for p in productos:
                        print("{:<6} {:<25} {:>12}".format(p.producto_id, p.nombre, f"${p.precio:.2f}"))

            elif op == "3":
                pid = pedir_int("ID: ")
                print("Deja vacío para no cambiar.")
                nombre = input("Nuevo nombre: ").strip() or None
                precio = input("Nuevo precio: ").strip() or None
                servicio.editar_producto(pid, nombre=nombre, precio=precio)
                print("✅ Actualizado.")

            elif op == "4":
                pid = pedir_int("ID: ")
                servicio.eliminar_producto(pid)
                print("✅ Eliminado.")

            elif op == "5":
                print("\nBuscar por:")
                print("1) ID")
                print("2) Nombre")
                print("3) Precio exacto")
                print("4) Rango de precio")
                tipo = input("Opción: ").strip()

                if tipo == "1":
                    pid = pedir_int("ID: ")
                    p = servicio.buscar_por_id(pid)
                    if p:
                        print("\n--- PRODUCTO ---")
                        print(f"ID    : {p.producto_id}")
                        print(f"Nombre: {p.nombre}")
                        print(f"Precio: ${p.precio:,.2f}")
                    else:
                        print("❌ No encontrado.")

                elif tipo == "2":
                    nombre = input("Nombre: ").strip()
                    p = servicio.buscar_por_nombre(nombre)
                    if p:
                        print("\n--- PRODUCTO ---")
                        print(f"ID    : {p.producto_id}")
                        print(f"Nombre: {p.nombre}")
                        print(f"Precio: ${p.precio:,.2f}")
                    else:
                        print("❌ No encontrado.")

                elif tipo == "3":
                    precio = input("Precio: ").strip()
                    resultados = servicio.buscar_por_precio(precio)
                    if not resultados:
                        print("❌ No encontrado.")
                    else:
                        print("\n{:<6} {:<25} {:>12}".format("ID", "NOMBRE", "PRECIO"))
                        print("-" * 50)
                        for p in resultados:
                            print("{:<6} {:<25} {:>12}".format(p.producto_id, p.nombre, f"${p.precio:,.2f}"))

                elif tipo == "4":
                    minimo = input("Precio mínimo: ").strip()
                    maximo = input("Precio máximo: ").strip()
                    resultados = servicio.buscar_por_rango_precio(minimo, maximo)
                    if not resultados:
                        print("❌ No encontrado.")
                    else:
                        print("\n{:<6} {:<25} {:>12}".format("ID", "NOMBRE", "PRECIO"))
                        print("-" * 50)
                        for p in resultados:
                            print("{:<6} {:<25} {:>12}".format(p.producto_id, p.nombre, f"${p.precio:,.2f}"))
                else:
                    print("❌ Opción inválida.")

            elif op == "0":
                break

            else:
                print("❌ Opción inválida.")

        except ValidacionError as e:
            print(f"⚠️ {e}")
        except NoEncontradoError as e:
            print(f"🔎 {e}")
        except PersistenciaError as e:
            print(f"💾 {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
