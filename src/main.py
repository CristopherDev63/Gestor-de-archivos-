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
from src.generador_test import generar_archivos_prueba

_CONFIG = obtener_configuracion()

CARPETA_ORIGEN: str = _CONFIG.carpeta_origen
REGLAS: list[dict] = [r.model_dump() for r in _CONFIG.reglas]
TEST_HABILITADO: bool = _CONFIG.test.habilitado
TEST_DIRECTORIO: str = _CONFIG.test.directorio_pruebas
TEST_CREAR_EJEMPLOS: bool = _CONFIG.test.crear_ejemplos


def generador_test() -> None:
    """
    Ejecuta el generador de archivos de prueba si la configuración
    de testeo está habilitada.
    """
    if not TEST_HABILITADO:
        print("[TEST] Modo de prueba deshabilitado.")
        return

    print(f"[TEST] Generando archivos de prueba en: {TEST_DIRECTORIO}")
    generar_archivos_prueba(_CONFIG.test)
    print("[TEST] Archivos de prueba creados correctamente.")


if __name__ == "__main__":
    generador_test()
