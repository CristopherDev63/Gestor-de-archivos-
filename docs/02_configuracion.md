# Módulo: `configuracion.py`

## Propósito

Cargar el archivo `config.yaml` desde el disco y devolver su contenido como un diccionario de Python.

## Dependencias

- `pathlib` → manejo de rutas del sistema operativo.
- `yaml` → parseo del archivo de configuración.
- `errores` → excepciones personalizadas.

## Funciones

### `carga_data(ruta: Path = RUTA_CONFIG) -> dict`

Lee el archivo YAML desde la ruta indicada y devuelve un diccionario.

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| `ruta`    | `Path` | `RUTA_CONFIG` | Ruta al archivo de configuración |

```python
data = carga_data()
# data => {"carpeta_origen": "...", "test": {...}, "reglas": [...]}
```

### `verificacion_de_datos() -> None`

Función预留 para validar los datos después de cargarlos. Actualmente vacía.

## Constantes

- `RUTA_CONFIG: Path` — Ruta absoluta a `config.yaml` desde la raíz del proyecto.

## Escalabilidad

Para agregar otro formato de configuración (ej. JSON, TOML):
- Crear una nueva función `carga_data_json()` o similar.
- Mantener la misma interfaz de retorno (`dict`).
