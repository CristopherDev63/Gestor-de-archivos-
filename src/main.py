"""Punto de entrada del gestor de descargas."""

import sys
from pathlib import Path

# Agrega la raíz del proyecto al sys.path para poder importar librerías
# desde la carpeta general del proyecto.
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))
