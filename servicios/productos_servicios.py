import json
import os
from dataclasses import asdict
from typing import List, Optional, Dict

from modelos.productos import Producto
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError

class ProductosServicios:
    def __init__(self, ruta_json: str):
        self.ruta_json = ruta_json
        self._data = self._cargar_data()
        self._productos: List[Producto] = self._hidratar(self._data.get("items", []))

    def _asegurar_carpeta(self):
        carpeta = os.path.dirname(self.ruta_json)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)

    def _cargar_data(self) -> Dict:
        self._asegurar_carpeta()

        if not os.path.exists(self.ruta_json):
            return {"ultimo_id": 0, "items": []}

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            return {"ultimo_id": 0, "items": []}

        data.setdefault("ultimo_id", 0)
        data.setdefault("items", [])
        return data

    def _guardar_data(self) -> None:
        try:
            self._data["items"] = [asdict(p) for p in self._productos]
            self._asegurar_carpeta()
            with open(self.ruta_json, "w", encoding="utf-8") as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)
        except OSError as e:
            raise PersistenciaError(f"No se pudo guardar el archivo JSON: {e}")


    def _hidratar(self, lista: List[Dict]) -> List[Producto]:
        out = []
        for p in lista:
            out.append(
                Producto(
                    producto_id=int(p["producto_id"]),
                    nombre=p["nombre"],
                    precio=float(p["precio"]),
                )
            )
        return out

    def _nuevo_id(self) -> int:
        self._data["ultimo_id"] = int(self._data.get("ultimo_id", 0)) + 1
        return self._data["ultimo_id"]

    # ===== CRUD =====

    def crear_producto(self, nombre: str, precio) -> Producto:
        nombre = (nombre or "").strip()
        if not nombre:
            raise ValidacionError("Nombre obligatorio.")

        try:
            precio = float(precio)
        except ValueError:
            raise ValidacionError("Precio debe ser numérico.")

        if precio < 0:
            raise ValidacionError("El precio no puede ser negativo.")

        nuevo = Producto(
            producto_id=self._nuevo_id(),
            nombre=nombre,
            precio=precio
        )

        self._productos.append(nuevo)
        self._guardar_data()
        return nuevo


    def listar(self) -> List[Producto]:
        return sorted(self._productos, key=lambda x: x.producto_id)

    def buscar_por_id(self, producto_id: int) -> Optional[Producto]:
        for p in self._productos:
            if p.producto_id == producto_id:
                return p
        return None

    def buscar_por_nombre(self, nombre: str) -> Optional[Producto]:
        nombre = (nombre or "").strip().lower()
        for p in self._productos:
            if p.nombre.lower() == nombre:
                return p
        return None
    def buscar_por_rango_precio(self, minimo, maximo) -> List[Producto]:
        try:
            minimo = float(minimo)
            maximo = float(maximo)
        except ValueError:
            raise ValidacionError("Min y max deben ser numéricos.")

        if minimo > maximo:
            raise ValidacionError("El mínimo no puede ser mayor que el máximo.")

        return [p for p in self._productos if minimo <= p.precio <= maximo]

    def editar_producto(self, producto_id: int, **kwargs) -> Producto:
        p = self.buscar_por_id(producto_id)
        if not p:
            raise NoEncontradoError("Producto no encontrado.")

        # Si permites editar precio, valida aquí:
        precio = kwargs.get("precio")
        if precio is not None and str(precio).strip():
            try:
                precio_float = float(precio)
            except ValueError:
                raise ValidacionError("Precio debe ser numérico.")
            if precio_float < 0:
                raise ValidacionError("El precio no puede ser negativo.")
            kwargs["precio"] = precio_float

        p.actualizar(**kwargs)
        self._guardar_data()
        return p


    def eliminar_producto(self, producto_id: int) -> None:
        antes = len(self._productos)
        self._productos = [p for p in self._productos if p.producto_id != producto_id]

        if len(self._productos) == antes:
            raise NoEncontradoError("Producto no encontrado.")

        self._guardar_data()


    # (Opcional) alias por si tu menú usa nombres genéricos
    def crear(self, nombre: str, precio):
        return self.crear_producto(nombre, precio)

    def editar(self, producto_id: int, **kwargs):
        return self.editar_producto(producto_id, **kwargs)

    def eliminar(self, producto_id: int):
        return self.eliminar_producto(producto_id)
    
    def total_productos(self) -> int:
        return len(self._productos)

import json
import os
from dataclasses import asdict
from typing import List, Optional, Dict

from modelos.trabajadores import Trabajador


class TrabajadoresServicios:
    def __init__(self, ruta_json: str):
        self.ruta_json = ruta_json
        self._data = self._cargar_data()
        self._trabajadores: List[Trabajador] = self._hidratar(self._data.get("items", []))

    def _asegurar_carpeta(self):
        carpeta = os.path.dirname(self.ruta_json)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)

    def _cargar_data(self) -> Dict:
        self._asegurar_carpeta()

        if not os.path.exists(self.ruta_json):
            return {"ultimo_id": 0, "items": []}

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            return {"ultimo_id": 0, "items": []}

        data.setdefault("ultimo_id", 0)
        data.setdefault("items", [])
        return data

    def _guardar_data(self) -> None:
        self._data["items"] = [asdict(t) for t in self._trabajadores]
        self._asegurar_carpeta()
        with open(self.ruta_json, "w", encoding="utf-8") as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def _hidratar(self, lista: List[Dict]) -> List[Trabajador]:
        out = []
        for t in lista:
            out.append(
                Trabajador(
                    trabajador_id=int(t["trabajador_id"]),
                    nombre=t["nombre"],
                    apellido=t["apellido"],
                    correo=t["correo"],
                    cargo=t["cargo"],
                )
            )
        return out

    def _nuevo_id(self) -> int:
        self._data["ultimo_id"] = int(self._data.get("ultimo_id", 0)) + 1
        return self._data["ultimo_id"]

    def _correo_valido(self, correo: str) -> bool:
        correo = (correo or "").strip()
        if "@" not in correo:
            return False
        dominio = correo.split("@")[-1]
        return "." in dominio

    # ===== CRUD =====

    def crear_trabajador(self, nombre: str, apellido: str, correo: str, cargo: str) -> Trabajador:
        nombre = (nombre or "").strip()
        apellido = (apellido or "").strip()
        correo = (correo or "").strip().lower()
        cargo = (cargo or "").strip()

        if not nombre or not apellido or not cargo:
            raise ValueError("Nombre, apellido y cargo son obligatorios.")
        if not self._correo_valido(correo):
            raise ValueError("Correo inválido.")
        if self.buscar_por_correo(correo) is not None:
            raise ValueError("Ya existe un trabajador con ese correo.")

        nuevo = Trabajador(
            trabajador_id=self._nuevo_id(),
            nombre=nombre,
            apellido=apellido,
            correo=correo,
            cargo=cargo,
        )
        self._trabajadores.append(nuevo)
        self._guardar_data()
        return nuevo

    def listar(self) -> List[Trabajador]:
        return sorted(self._trabajadores, key=lambda x: x.trabajador_id)

    def total_trabajadores(self) -> int:
        return len(self._trabajadores)

    def buscar_por_id(self, trabajador_id: int) -> Optional[Trabajador]:
        for t in self._trabajadores:
            if t.trabajador_id == trabajador_id:
                return t
        return None

    def buscar_por_correo(self, correo: str) -> Optional[Trabajador]:
        correo = (correo or "").strip().lower()
        for t in self._trabajadores:
            if t.correo == correo:
                return t
        return None

    def buscar_por_nombre(self, nombre: str) -> List[Trabajador]:
        nombre = (nombre or "").strip().lower()
        return [t for t in self._trabajadores if t.nombre.lower() == nombre]

    def buscar_por_apellido(self, apellido: str) -> List[Trabajador]:
        apellido = (apellido or "").strip().lower()
        return [t for t in self._trabajadores if t.apellido.lower() == apellido]

    def editar_trabajador(self, trabajador_id: int, **kwargs) -> Trabajador:
        t = self.buscar_por_id(trabajador_id)
        if not t:
            raise ValueError("Trabajador no encontrado.")

        correo = kwargs.get("correo")
        if correo is not None and correo.strip():
            nuevo = correo.strip().lower()
            if not self._correo_valido(nuevo):
                raise ValueError("Correo inválido.")
            existente = self.buscar_por_correo(nuevo)
            if existente and existente.trabajador_id != trabajador_id:
                raise ValueError("Ese correo ya lo usa otro trabajador.")

        t.actualizar(**kwargs)
        self._guardar_data()
        return t

    def eliminar_trabajador(self, trabajador_id: int) -> None:
        antes = len(self._trabajadores)
        self._trabajadores = [t for t in self._trabajadores if t.trabajador_id != trabajador_id]
        if len(self._trabajadores) == antes:
            raise ValueError("Trabajador no encontrado.")
        self._guardar_data()

    # Alias por si tu menú usa nombres genéricos
    def crear(self, nombre: str, apellido: str, correo: str, cargo: str):
        return self.crear_trabajador(nombre, apellido, correo, cargo)

    def editar(self, trabajador_id: int, **kwargs):
        return self.editar_trabajador(trabajador_id, **kwargs)

    def eliminar(self, trabajador_id: int):
        return self.eliminar_trabajador(trabajador_id)
