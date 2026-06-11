# Módulo: `main.py`

## Propósito

Punto de entrada de la aplicación. Configura el `sys.path` y orquesta la ejecución.

## Funcionalidad

- Agrega la raíz del proyecto al `sys.path` para importar librerías desde cualquier parte del proyecto.
- Contiene el bloque `if __name__ == "__main__":` que ejecuta la lógica principal.

## Estructura

```python
import sys
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))

# El resto de la lógica va aquí
```

## Escalabilidad

`main.py` debe mantenerse delgado. La lógica de negocio debe vivir en otros módulos. `main.py` solo importa y coordina:

```python
from src.contratos_pydantic import obtener_configuracion
from src.organizador import organizar_archivos

def main() -> None:
    config = obtener_configuracion()
    organizar_archivos(config)

if __name__ == "__main__":
    main()
```
