"""Funciones para cargar y validar la configuración del gestor de descargas."""

from pathlib import Path

import yaml

from src import errores

RUTA_CONFIG: Path = Path(__file__).resolve().parent.parent / "config.yaml"


def carga_data(ruta: Path = RUTA_CONFIG) -> dict:
    """
    Carga el archivo de configuración YAML y devuelve su contenido
    como un diccionario.

    Args:
        ruta: Ruta al archivo de configuración. Por defecto usa la
              constante RUTA_CONFIG.

    Returns:
        Diccionario con los datos de configuración.
    """
    with open(ruta, "r", encoding="utf-8") as archivo:
        data: dict = yaml.safe_load(archivo)
    return data


def verificacion_de_datos() -> None:
    """Valida los datos de configuración cargados."""
    pass
