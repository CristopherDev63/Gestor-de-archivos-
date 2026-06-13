"""Punto de entrada del gestor de archivo inteligente."""

import shutil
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


def escanear_archivos(ruta: str) -> list[Path]:
    """
    Escanea todos los archivos dentro de la ruta especificada.

    Args:
        ruta: Ruta del directorio a escanear.

    Returns:
        Lista de objetos Path de los archivos encontrados.
    """
    directorio = Path(ruta)
    if not directorio.exists():
        return []
    return [archivo for archivo in directorio.rglob("*") if archivo.is_file()]


def clasificar_archivos(archivos: list[Path], reglas: list[dict]) -> dict[str, list[Path]]:
    """
    Clasifica los archivos escaneados según las extensiones de cada regla.

    Args:
        archivos: Lista de archivos escaneados.
        reglas: Lista de reglas con 'nombre' y 'extensiones'.

    Returns:
        Diccionario con nombre de regla como clave y lista de archivos
        que coinciden como valor.
    """
    clasificacion: dict[str, list[Path]] = {}

    for regla in reglas:
        nombre = regla["nombre"]
        extensiones = regla["extensiones"]
        coincidentes = [archivo for archivo in archivos if archivo.suffix.lower() in extensiones]
        if coincidentes:
            clasificacion[nombre] = coincidentes

    return clasificacion


def crear_directorios_destino(clasificacion: dict[str, list[Path]], reglas: list[dict], destino_base: str) -> None:
    """
    Crea los directorios de destino dentro de la carpeta base
    según las categorías de la clasificación.

    Args:
        clasificacion: Diccionario con nombre de regla como clave
                       y lista de archivos como valor.
        reglas: Lista de reglas para obtener el nombre de cada carpeta.
        destino_base: Ruta base donde se crearán los subdirectorios.
    """
    base = Path(destino_base)
    nombre_a_carpeta = {r["nombre"]: r["carpeta"] for r in reglas}

    for nombre_categoria in clasificacion:
        carpeta = nombre_a_carpeta.get(nombre_categoria)
        if carpeta is None:
            continue
        ruta_destino = base / carpeta
        try:
            ruta_destino.mkdir(parents=True, exist_ok=True)
            print(f"[DIR] Creado: {ruta_destino}")
        except OSError as e:
            raise errores.ErrorCrearCarpeta(
                f"No se pudo crear la carpeta {ruta_destino}: {e}"
            ) from e


def mover_archivos(
    clasificacion: dict[str, list[Path]],
    reglas: list[dict],
    destino_base: str,
) -> dict[str, list[Path]]:
    """
    Mueve los archivos clasificados a sus carpetas de destino.

    Args:
        clasificacion: {nombre_categoria: [archivos_origen]}
        reglas: Lista de reglas con 'nombre' y 'carpeta'.
        destino_base: Ruta base donde están las subcarpetas.

    Returns:
        Diccionario con 'ok' y 'fallos'.
    """
    base = Path(destino_base)
    nombre_a_carpeta = {r["nombre"]: r["carpeta"] for r in reglas}
    ok: list[Path] = []
    fallos: list[Path] = []

    for nombre_categoria, archivos in clasificacion.items():
        carpeta = nombre_a_carpeta.get(nombre_categoria)
        if carpeta is None:
            fallos.extend(archivos)
            continue

        destino_carpeta = base / carpeta
        destino_carpeta.mkdir(parents=True, exist_ok=True)

        for archivo in archivos:
            destino = destino_carpeta / archivo.name
            try:
                shutil.move(str(archivo), str(destino))
                ok.append(destino)
            except (OSError, shutil.Error) as e:
                raise errores.ErrorSistemaArchivos(
                    f"No se pudo mover {archivo.name} a {destino_carpeta}: {e}"
                ) from e

    return {"ok": ok, "fallos": fallos}


if __name__ == "__main__":
    ruta_origen = TEST_DIRECTORIO if TEST_HABILITADO else CARPETA_ORIGEN

    if TEST_HABILITADO:
        generador_test()

    archivos = escanear_archivos(ruta_origen)
    print(f"[INFO] Archivos encontrados: {len(archivos)}")

    if not archivos:
        print("[INFO] No hay archivos para organizar.")
        sys.exit(0)

    clasificacion = clasificar_archivos(archivos, REGLAS)
    print(f"[INFO] Categorías detectadas: {len(clasificacion)}")

    crear_directorios_destino(clasificacion, REGLAS, ruta_origen)

    resultado = mover_archivos(clasificacion, REGLAS, ruta_origen)
    print(f"[INFO] Movidos: {len(resultado['ok'])} | Fallos: {len(resultado['fallos'])}")
