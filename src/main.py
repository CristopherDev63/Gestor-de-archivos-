"""Punto de entrada del gestor de archivo inteligente."""

import sys
from pathlib import Path

# Agrega la raíz del proyecto al sys.path para poder importar librerías
# desde la carpeta general del proyecto.
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))

from src import configuracion, contratos_pydantic, errores
from src.contratos_pydantic import obtener_configuracion

_CONFIG = obtener_configuracion()

CARPETA_ORIGEN: str = _CONFIG.carpeta_origen
REGLAS: list[dict] = [r.model_dump() for r in _CONFIG.reglas]
TEST_HABILITADO: bool = _CONFIG.test.habilitado
TEST_DIRECTORIO: str = _CONFIG.test.directorio_pruebas
TEST_CREAR_EJEMPLOS: bool = _CONFIG.test.crear_ejemplos

if __name__ == "__main__":
    pass
