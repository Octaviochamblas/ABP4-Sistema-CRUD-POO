class AppError(Exception):
    """Error base de la aplicación."""


class ValidacionError(AppError):
    """Datos inválidos (campos vacíos, formato incorrecto, duplicados)."""


class NoEncontradoError(AppError):
    """Entidad no encontrada (ID inexistente)."""


class PersistenciaError(AppError):
    """Problemas leyendo/escribiendo el JSON."""