# Módulo: `contratos_pydantic.py`

## Propósito

Definir los modelos de datos con Pydantic y validar la configuración cargada.

## Dependencias

- `pathlib` → manejo de rutas.
- `yaml` → soporte para carga de datos.
- `pydantic.BaseModel` → modelos de datos con validación automática.
- `errores` → excepciones personalizadas.
- `configuracion.carga_data` → obtener los datos crudos.

## Modelos

### `ReglaOrganizacion`

| Campo        | Tipo     | Descripción                     |
|--------------|----------|---------------------------------|
| `nombre`     | `str`    | Nombre de la categoría          |
| `carpeta`    | `str`    | Subcarpeta de destino           |
| `extensiones` | `list[str]` | Extensiones que agrupa      |

### `TestConfig`

| Campo               | Tipo   | Default              | Descripción                  |
|---------------------|--------|----------------------|------------------------------|
| `habilitado`        | `bool` | `False`              | Activa el modo de prueba     |
| `directorio_pruebas` | `str`  | `"./test_descargas"` | Carpeta para pruebas         |
| `crear_ejemplos`    | `bool` | `True`               | Crea archivos de ejemplo     |

### `Configuracion`

| Campo           | Tipo             | Default              | Descripción              |
|-----------------|------------------|----------------------|--------------------------|
| `carpeta_origen` | `str`           | `"./descargas"`      | Carpeta a monitorear     |
| `test`          | `TestConfig`     | `TestConfig()`       | Configuración de pruebas |
| `reglas`        | `list[ReglaOrganizacion]` | `[]`        | Reglas de organización   |

## Funciones

### `validar_configuracion(data: dict) -> Configuracion`

Valida un diccionario contra el modelo `Configuracion`.

```python
cfg = validar_configuracion({"carpeta_origen": "./x", "reglas": []})
```

### `obtener_configuracion() -> Configuracion`

Carga desde YAML y valida en un solo paso.

```python
cfg = obtener_configuracion()
print(cfg.carpeta_origen)  # "./descargas"
```

## Escalabilidad

Para agregar nuevos campos al `config.yaml`:
1. Agregar el campo al modelo Pydantic correspondiente.
2. La validación es automática, no requiere cambios en otras funciones.
