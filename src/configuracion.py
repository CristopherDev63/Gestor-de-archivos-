"""Funciones para cargar y validar la configuración del gestor de archivo inteligente."""

from pathlib import Path

import yaml

from src import errores

RUTA_CONFIG: Path = Path(__file__).resolve().parent.parent / "config.yaml"


def carga_data(ruta: Path = RUTA_CONFIG) -> dict:
    """
    Carga el archivo de configuración YAML y devuelve su contenido
    como un diccionario.

    Args:
        ruta: Ruta al archivo de configuración.

    Returns:
        Diccionario con los datos de configuración.
    """
    with open(ruta, "r", encoding="utf-8") as archivo:
        data: dict = yaml.safe_load(archivo)
    return data

