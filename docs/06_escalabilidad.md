# Escalabilidad del proyecto

## Cómo agregar nuevas funcionalidades

### 1. Nueva fuente de configuración (JSON, TOML, variables de entorno)

- Crear una función en `configuracion.py` que retorne un `dict`.
- Los modelos Pydantic de `contratos_pydantic.py` ya validan cualquier `dict`, sin importar su origen.

### 2. Nuevas reglas de organización

- Solo editar `config.yaml` y agregar otra entrada en `reglas:`.

### 3. Nueva excepción personalizada

- Agregar la clase en `errores.py` heredando de la rama correspondiente.

### 4. Nuevo módulo de funcionalidad (ej. monitor de archivos, notificaciones)

- Crear un archivo nuevo en `src/` (ej. `src/monitor.py`, `src/notificaciones.py`).
- Importarlo desde `main.py` o desde donde corresponda.

### 5. Pruebas unitarias

- Crear directorio `tests/` en la raíz.
- Usar `pytest` y nombrar los archivos como `test_<modulo>.py`.

## Estructura recomendada a futuro

```
gestor_descargas/
├── config.yaml
├── requirements.txt
├── README.md
├── docs/
│   └── ...
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── configuracion.py
│   ├── contratos_pydantic.py
│   ├── errores.py
│   ├── monitor.py        # (futuro) Vigilar la carpeta de descargas
│   ├── organizador.py    # (futuro) Mover archivos a sus carpetas
│   └── utilidades.py     # (futuro) Funciones auxiliares
└── tests/
    ├── test_configuracion.py
    ├── test_contratos_pydantic.py
    └── test_errores.py
```
