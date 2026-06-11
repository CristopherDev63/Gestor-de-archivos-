"""Modelos y contratos de datos del gestor de descargas."""

from pathlib import Path

import yaml
from pydantic import BaseModel, Field

from src import errores
from src.configuracion import carga_data


class ReglaOrganizacion(BaseModel):
    """Define una regla de organización para un tipo de archivo."""

    nombre: str
    carpeta: str
    extensiones: list[str]


class TestConfig(BaseModel):
    """Configuración del modo de prueba."""

    habilitado: bool = False
    directorio_pruebas: str = "./test_descargas"
    crear_ejemplos: bool = True


class Configuracion(BaseModel):
    """Modelo principal de la configuración del gestor."""

    carpeta_origen: str = "./descargas"
    test: TestConfig = Field(default_factory=TestConfig)
    reglas: list[ReglaOrganizacion] = Field(default_factory=list)


def validar_configuracion(data: dict) -> Configuracion:
    """
    Valida los datos de configuración usando los modelos de Pydantic.

    Args:
        data: Diccionario con los datos de configuración.

    Returns:
        Instancia de Configuracion validada.
    """
    return Configuracion.model_validate(data)


def obtener_configuracion() -> Configuracion:
    """
    Carga y valida la configuración completa del sistema.

    Returns:
        Instancia de Configuracion lista para usar.
    """
    data = carga_data()
    return validar_configuracion(data)
