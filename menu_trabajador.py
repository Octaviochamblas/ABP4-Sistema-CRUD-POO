from servicios.trabajadores_servicios import TrabajadoresServicios
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError

def pedir_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("❌ Debe ser un número.")


def imprimir_trabajador(t):
    print("\n--- TRABAJADOR ---")
    print(f"ID      : {t.trabajador_id}")
    print(f"Nombre  : {t.nombre}")
    print(f"Apellido: {t.apellido}")
    print(f"Correo  : {t.correo}")
    print(f"Cargo   : {t.cargo}")


def menu_trabajadores(servicio: TrabajadoresServicios):
    while True:
        print("\n=== MENÚ TRABAJADORES ===")
        print("1) Agregar trabajador")
        print("2) Listar trabajadores")
        print("3) Editar trabajador")
        print("4) Eliminar trabajador")
        print("5) Buscar (ID / nombre / apellido / correo)")
        print("0) Volver")

        op = input("Opción: ").strip()

        try:
            if op == "1":
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                correo = input("Correo: ")
                cargo = input("Cargo: ")

                t = servicio.crear_trabajador(nombre, apellido, correo, cargo)

                print("\n✅ Trabajador agregado correctamente")
                print("┌" + "─"*54 + "┐")
                print(f"│ ID      : {t.trabajador_id:<43}│")
                print(f"│ Nombre  : {t.nombre:<43}│")
                print(f"│ Apellido: {t.apellido:<43}│")
                print(f"│ Correo  : {t.correo:<43}│")
                print(f"│ Cargo   : {t.cargo:<43}│")
                print("└" + "─"*54 + "┘")
                print(f"👷 Total trabajadores registrados: {servicio.total_trabajadores()}")

            elif op == "2":
                trabajadores = servicio.listar()
                if not trabajadores:
                    print("(sin trabajadores)")
                else:
                    print("\n{:<6} {:<16} {:<16} {:<28} {:<16}".format("ID", "NOMBRE", "APELLIDO", "CORREO", "CARGO"))
                    print("-" * 90)
                    for t in trabajadores:
                        print("{:<6} {:<16} {:<16} {:<28} {:<16}".format(
                            t.trabajador_id, t.nombre, t.apellido, t.correo, t.cargo
                        ))

            elif op == "3":
                tid = pedir_int("ID: ")
                print("Deja vacío para no cambiar.")
                nombre = input("Nuevo nombre: ").strip() or None
                apellido = input("Nuevo apellido: ").strip() or None
                correo = input("Nuevo correo: ").strip() or None
                cargo = input("Nuevo cargo: ").strip() or None

                servicio.editar_trabajador(tid, nombre=nombre, apellido=apellido, correo=correo, cargo=cargo)
                print("✅ Actualizado.")

            elif op == "4":
                tid = pedir_int("ID: ")
                servicio.eliminar_trabajador(tid)
                print("✅ Eliminado.")

            elif op == "5":
                print("\nBuscar por:")
                print("1) ID")
                print("2) Nombre")
                print("3) Apellido")
                print("4) Correo")
                tipo = input("Opción: ").strip()

                if tipo == "1":
                    tid = pedir_int("ID: ")
                    t = servicio.buscar_por_id(tid)
                    if t:
                        imprimir_trabajador(t)
                    else:
                        print("❌ No encontrado.")

                elif tipo == "2":
                    nombre = input("Nombre: ")
                    res = servicio.buscar_por_nombre(nombre)
                    if not res:
                        print("❌ No encontrado.")
                    else:
                        for t in res:
                            imprimir_trabajador(t)

                elif tipo == "3":
                    apellido = input("Apellido: ")
                    res = servicio.buscar_por_apellido(apellido)
                    if not res:
                        print("❌ No encontrado.")
                    else:
                        for t in res:
                            imprimir_trabajador(t)

                elif tipo == "4":
                    correo = input("Correo: ")
                    t = servicio.buscar_por_correo(correo)
                    if t:
                        imprimir_trabajador(t)
                    else:
                        print("❌ No encontrado.")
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