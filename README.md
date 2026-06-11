# Gestor Inteligente de Descargas

Sistema que organiza automáticamente los archivos detectados en una carpeta de descargas, moviéndolos a subcarpetas según su tipo (extensión), basándose en reglas definidas en un archivo de configuración YAML.

## Características

- Monitorea una carpeta de descargas en busca de nuevos archivos.
- Lee un archivo de configuración YAML que define reglas de organización.
- Crea automáticamente las carpetas de destino si no existen.
- Clasifica y mueve los archivos según su extensión.
- Fácil de configurar y extender.

## Requisitos

- Python 3.13 o superior
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clona el repositorio:
   ```bash
   git clone <url-del-repositorio>
   cd gestor_descargas
   ```

2. Crea y activa un entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

```bash
python src/main.py
```

## Configuración

El sistema utiliza un archivo `config.yaml` donde se definen las reglas de organización. Ejemplo:

```yaml
carpeta_origen: "./descargas"

reglas:
  - nombre: "Imágenes"
    carpeta: "imagenes"
    extensiones:
      - ".jpg"
      - ".jpeg"
      - ".png"
      - ".gif"
      - ".webp"

  - nombre: "Documentos"
    carpeta: "documentos"
    extensiones:
      - ".pdf"
      - ".docx"
      - ".txt"
      - ".xlsx"

  - nombre: "Videos"
    carpeta: "videos"
    extensiones:
      - ".mp4"
      - ".mkv"
      - ".avi"
      - ".mov"

  - nombre: "Música"
    carpeta: "musica"
    extensiones:
      - ".mp3"
      - ".wav"
      - ".flac"
      - ".aac"

  - nombre: "Comprimidos"
    carpeta: "comprimidos"
    extensiones:
      - ".zip"
      - ".rar"
      - ".tar.gz"
      - ".7z"

  - nombre: "Otros"
    carpeta: "otros"
    extensiones: []
```

## Documentación técnica

Consulta la documentación detallada en [`docs/`](docs/README.md):

- [`01_arquitectura.md`](docs/01_arquitectura.md) — Arquitectura y flujo de datos
- [`02_configuracion.md`](docs/02_configuracion.md) — Carga de configuración
- [`03_contratos_pydantic.md`](docs/03_contratos_pydantic.md) — Modelos Pydantic
- [`04_errores.md`](docs/04_errores.md) — Excepciones personalizadas
- [`05_main.md`](docs/05_main.md) — Punto de entrada
- [`06_escalabilidad.md`](docs/06_escalabilidad.md) — Guía de escalabilidad

## Estructura del proyecto

```
gestor_descargas/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── configuracion.py
│   ├── contratos_pydantic.py
│   └── errores.py
├── config.yaml
├── README.md
└── requirements.txt
```
