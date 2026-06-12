"""Genera archivos de prueba para verificar la organización del gestor."""

from pathlib import Path

from src import errores
from src.contratos_pydantic import TestConfig


def generar_archivos_prueba(config_test: TestConfig) -> None:
    """
    Crea archivos de ejemplo con distintas extensiones dentro del
    directorio de pruebas.

    Args:
        config_test: Configuración del modo de prueba validada por Pydantic.
    """
    directorio = Path(config_test.directorio_pruebas)

    try:
        directorio.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise errores.ErrorPruebas(
            f"No se pudo crear el directorio de pruebas: {directorio}"
        ) from e

    extensiones = [".jpg", ".png", ".pdf", ".docx", ".mp3", ".mp4", ".zip", ".txt"]

    for ext in extensiones:
        archivo = directorio / f"ejemplo{ext}"
        try:
            archivo.touch(exist_ok=True)
        except OSError as e:
            raise errores.ErrorPruebas(
                f"No se pudo crear el archivo de prueba: {archivo}"
            ) from e


def limpiar_archivos_prueba(config_test: TestConfig) -> None:
    """
    Elimina los archivos de prueba creados en el directorio de pruebas.

    Args:
        config_test: Configuración del modo de prueba validada por Pydantic.
    """
    directorio = Path(config_test.directorio_pruebas)

    if not directorio.exists():
        return

    for archivo in directorio.iterdir():
        if archivo.is_file():
            try:
                archivo.unlink()
            except OSError as e:
                raise errores.ErrorPruebas(
                    f"No se pudo eliminar el archivo de prueba: {archivo}"
                ) from e
