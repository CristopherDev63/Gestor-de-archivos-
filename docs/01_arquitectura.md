# Arquitectura del proyecto

## Visión general

El gestor de archivo inteligente sigue una arquitectura modular con separación clara de responsabilidades. Cada módulo dentro de `src/` tiene un propósito único y bien definido.

```
src/
├── __init__.py           # Marca src/ como paquete Python
├── main.py               # Punto de entrada de la aplicación
├── configuracion.py      # Carga del archivo YAML
├── contratos_pydantic.py # Modelos y validación con Pydantic
└── errores.py            # Jerarquía de excepciones personalizadas
```

## Flujo de datos

```
config.yaml
    │
    ▼
configuracion.py (carga_data)
    │
    ▼
contratos_pydantic.py (validar_configuracion → obtener_configuracion)
    │
    ▼
main.py (punto de entrada)
```

## Principios

1. **Separación de responsabilidades**: cada archivo hace una cosa.
2. **Validación temprana**: los datos se validan en cuanto entran al sistema.
3. **Errores explícitos**: excepciones personalizadas para casos concretos.
4. **Escalabilidad**: agregar nuevas funcionalidades implica crear nuevos módulos sin tocar los existentes.
