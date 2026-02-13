import json
import os
from dataclasses import asdict
from typing import List, Optional, Dict

from modelos.trabajadores import Trabajador
from servicios.errores import ValidacionError, NoEncontradoError, PersistenciaError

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
        except OSError as e:
            raise PersistenciaError(f"No se pudo leer el archivo JSON: {e}")


        data.setdefault("ultimo_id", 0)
        data.setdefault("items", [])
        return data

    def _guardar_data(self) -> None:
        try:
            self._data["items"] = [asdict(t) for t in self._trabajadores]
            self._asegurar_carpeta()
            with open(self.ruta_json, "w", encoding="utf-8") as f:
                json.dump(self._data, f, ensure_ascii=False, indent=2)
        except OSError as e:
            raise PersistenciaError(f"No se pudo guardar el archivo JSON: {e}")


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
            raise ValidacionError("Nombre, apellido y cargo son obligatorios.")
        if not self._correo_valido(correo):
            raise ValidacionError("Correo inválido.")
        if self.buscar_por_correo(correo) is not None:
            raise ValidacionError("Ya existe un trabajador con ese correo.")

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
            raise NoEncontradoError("Trabajador no encontrado.")

        correo = kwargs.get("correo")
        if correo is not None and correo.strip():
            nuevo = correo.strip().lower()
            if not self._correo_valido(nuevo):
                raise ValidacionError("Correo inválido.")
            existente = self.buscar_por_correo(nuevo)
            if existente and existente.trabajador_id != trabajador_id:
                raise ValidacionError("Ese correo ya lo usa otro trabajador.")

        t.actualizar(**kwargs)
        self._guardar_data()
        return t


    def eliminar_trabajador(self, trabajador_id: int) -> None:
        antes = len(self._trabajadores)
        self._trabajadores = [t for t in self._trabajadores if t.trabajador_id != trabajador_id]
        if len(self._trabajadores) == antes:
            raise NoEncontradoError("Trabajador no encontrado.")
        self._guardar_data()


    # Alias por si tu menú usa nombres genéricos
    def crear(self, nombre: str, apellido: str, correo: str, cargo: str):
        return self.crear_trabajador(nombre, apellido, correo, cargo)

    def editar(self, trabajador_id: int, **kwargs):
        return self.editar_trabajador(trabajador_id, **kwargs)

    def eliminar(self, trabajador_id: int):
        return self.eliminar_trabajador(trabajador_id)
