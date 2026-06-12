"""Excepciones personalizadas del gestor de archivo inteligente."""


class ErrorGestor(Exception):
    """Excepción base del gestor de archivo inteligente."""
    pass


class ErrorConfiguracion(ErrorGestor):
    """Error relacionado con la configuración del sistema."""
    pass


class ErrorArchivoNoEncontrado(ErrorConfiguracion):
    """El archivo de configuración no existe en la ruta especificada."""
    pass


class ErrorYAMLInvalido(ErrorConfiguracion):
    """El archivo YAML tiene una sintaxis inválida."""
    pass


class ErrorDatosInvalidos(ErrorConfiguracion):
    """Los datos de configuración no cumplen con el formato esperado."""
    pass


class ErrorSistemaArchivos(ErrorGestor):
    """Error al operar sobre el sistema de archivos."""
    pass


class ErrorPermiso(ErrorSistemaArchivos):
    """Permiso denegado para leer, escribir o mover archivos."""
    pass


class ErrorArchivoDuplicado(ErrorSistemaArchivos):
    """El archivo de destino ya existe."""
    pass


class ErrorArchivoInexistente(ErrorSistemaArchivos):
    """El archivo a mover ya no existe en la ubicación de origen."""
    pass


class ErrorCrearCarpeta(ErrorSistemaArchivos):
    """No se pudo crear la carpeta de destino."""
    pass


class ErrorDiscoLleno(ErrorSistemaArchivos):
    """Espacio en disco insuficiente para completar la operación."""
    pass


class ErrorPruebas(ErrorGestor):
    """Error durante la ejecución del modo de prueba."""
    pass
