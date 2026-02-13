from servicios.clientes_servicios import ClientesServicios
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError


def pedir_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("❌ Debe ser un número.")


def menu_clientes(servicio: ClientesServicios):
    while True:
        print("\n=== MENÚ CLIENTES ===")
        print("1) Agregar cliente")
        print("2) Listar clientes")
        print("3) Editar cliente")
        print("4) Eliminar cliente")
        print("5) Buscar cliente")
        print("0) Volver")

        op = input("Opción: ").strip()

        try:
            if op == "1":
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                correo = input("Correo: ")
                c = servicio.crear_cliente(nombre, apellido, correo)
                print(c.resumen())


            elif op == "2":
                clientes = servicio.listar()
                if not clientes:
                    print("(sin clientes)")
                else:
                    print("\n{:<6} {:<18} {:<18} {:<30}".format("ID", "NOMBRE", "APELLIDO", "CORREO"))
                    print("-" * 75)
                    for c in clientes:
                        print("{:<6} {:<18} {:<18} {:<30}".format(
                            c.cliente_id, c.nombre, c.apellido, c.correo
                        ))


            elif op == "3":
                cid = pedir_int("ID: ")
                print("Deja vacío para no cambiar.")
                nombre = input("Nuevo nombre: ").strip() or None
                apellido = input("Nuevo apellido: ").strip() or None
                correo = input("Nuevo correo: ").strip() or None
                servicio.editar_cliente(cid, nombre=nombre, apellido=apellido, correo=correo)
                print("✅ Actualizado.")

            elif op == "4":
                cid = pedir_int("ID: ")
                servicio.eliminar_cliente(cid)
                print("✅ Eliminado.")

            elif op == "5":
                print("\nBuscar por:")
                print("1) ID")
                print("2) Nombre")
                print("3) Apellido")
                print("4) Correo")

                tipo = input("Opción: ").strip()

                if tipo == "1":
                    cid = pedir_int("ID: ")
                    c = servicio.buscar_por_id(cid)
                    if c:
                        print(f"✅ {c.cliente_id} - {c.nombre_completo()} | {c.correo}")
                    else:
                        print("❌ No encontrado.")

                elif tipo == "2":
                    nombre = input("Nombre: ")
                    resultados = servicio.buscar_por_nombre(nombre)
                    for c in resultados:
                        print(f"{c.cliente_id} - {c.nombre_completo()} | {c.correo}")

                elif tipo == "3":
                    apellido = input("Apellido: ")
                    resultados = servicio.buscar_por_apellido(apellido)
                    for c in resultados:
                        print(f"{c.cliente_id} - {c.nombre_completo()} | {c.correo}")

                elif tipo == "4":
                    correo = input("Correo: ")
                    c = servicio.buscar_por_correo(correo)
                    if c:
                        print(f"✅ {c.cliente_id} - {c.nombre_completo()} | {c.correo}")
                    else:
                        print("❌ No encontrado.")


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