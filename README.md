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
