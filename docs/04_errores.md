# Módulo: `errores.py`

## Propósito

Definir una jerarquía de excepciones personalizadas para capturar errores de forma granular.

## Jerarquía

```
ErrorGestor (base)
├── ErrorConfiguracion
│   ├── ErrorArchivoNoEncontrado
│   ├── ErrorYAMLInvalido
│   └── ErrorDatosInvalidos
├── ErrorSistemaArchivos
│   ├── ErrorPermiso
│   ├── ErrorArchivoDuplicado
│   ├── ErrorArchivoInexistente
│   ├── ErrorCrearCarpeta
│   └── ErrorDiscoLleno
└── ErrorPruebas
```

## Uso

Captura específica:
```python
from src.errores import ErrorYAMLInvalido, ErrorArchivoNoEncontrado

try:
    data = carga_data()
except ErrorArchivoNoEncontrado:
    print("El archivo de configuración no existe")
except ErrorYAMLInvalido:
    print("El YAML tiene errores de sintaxis")
```

Captura genérica:
```python
from src.errores import ErrorGestor

try:
    ...
except ErrorGestor as e:
    print(f"Error del gestor: {e}")
```

## Escalabilidad

Agregar una nueva excepción:
1. Crear la clase heredando de la excepción base correspondiente.
2. No requiere modificar ningún otro archivo.

```python
class ErrorRed(ErrorGestor):
    """Error de conexión de red."""
    pass
```
