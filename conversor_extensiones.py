#!/usr/bin/env python3
"""
Conversor de extensiones de archivos
Soporta múltiples formatos: imágenes, audio, video, documentos, etc.
"""

import os
import sys
import argparse
from pathlib import Path

# Diccionario de conversiones soportas por formato
CONVERSIONES_IMAGENES = {
    'webp': ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'ico'],
    'png': ['jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp', 'ico'],
    'jpg': ['png', 'gif', 'bmp', 'tiff', 'webp', 'ico'],
    'jpeg': ['png', 'gif', 'bmp', 'tiff', 'webp', 'ico'],
    'gif': ['png', 'jpg', 'jpeg', 'bmp', 'tiff', 'webp'],
    'bmp': ['png', 'jpg', 'jpeg', 'gif', 'tiff', 'webp', 'ico'],
    'tiff': ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'],
    'ico': ['png', 'jpg', 'jpeg', 'bmp'],
    'svg': ['png', 'jpg', 'jpeg', 'ico', 'pdf'],
}

CONVERSIONES_AUDIO = {
    'mp3': ['wav', 'flac', 'aac', 'ogg', 'wma', 'm4a'],
    'wav': ['mp3', 'flac', 'aac', 'ogg', 'wma', 'm4a'],
    'flac': ['mp3', 'wav', 'aac', 'ogg', 'wma', 'm4a'],
    'aac': ['mp3', 'wav', 'flac', 'ogg', 'wma', 'm4a'],
    'ogg': ['mp3', 'wav', 'flac', 'aac', 'wma', 'm4a'],
    'wma': ['mp3', 'wav', 'flac', 'aac', 'ogg', 'm4a'],
    'm4a': ['mp3', 'wav', 'flac', 'aac', 'ogg', 'wma'],
}

CONVERSIONES_VIDEO = {
    'mp4': ['avi', 'mkv', 'mov', 'wmv', 'flv', 'webm', 'm4v'],
    'avi': ['mp4', 'mkv', 'mov', 'wmv', 'flv', 'webm', 'm4v'],
    'mkv': ['mp4', 'avi', 'mov', 'wmv', 'flv', 'webm', 'm4v'],
    'mov': ['mp4', 'avi', 'mkv', 'wmv', 'flv', 'webm', 'm4v'],
    'wmv': ['mp4', 'avi', 'mkv', 'mov', 'flv', 'webm', 'm4v'],
    'flv': ['mp4', 'avi', 'mkv', 'mov', 'wmv', 'webm', 'm4v'],
    'webm': ['mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'm4v'],
    'm4v': ['mp4', 'avi', 'mkv', 'mov', 'wmv', 'flv', 'webm'],
}

CONVERSIONES_DOCUMENTOS = {
    'pdf': ['txt', 'docx', 'odt', 'html'],
    'docx': ['pdf', 'txt', 'odt', 'html', 'rtf'],
    'odt': ['pdf', 'txt', 'docx', 'html', 'rtf'],
    'txt': ['pdf', 'docx', 'odt', 'html', 'rtf'],
    'html': ['pdf', 'txt', 'docx', 'odt'],
    'rtf': ['pdf', 'txt', 'docx', 'odt'],
}

CONVERSIONES_COMPRESION = {
    'zip': ['tar', 'gz', 'rar', '7z'],
    'tar': ['zip', 'gz', 'rar', '7z'],
    'gz': ['zip', 'tar', 'rar', '7z'],
    'rar': ['zip', 'tar', 'gz', '7z'],
    '7z': ['zip', 'tar', 'gz', 'rar'],
}

# Combinar todas las conversiones
TODAS_CONVERSIONES = {}
for origen, destinos in CONVERSIONES_IMAGENES.items():
    TODAS_CONVERSIONES[origen] = destinos
for origen, destinos in CONVERSIONES_AUDIO.items():
    TODAS_CONVERSIONES[origen] = destinos
for origen, destinos in CONVERSIONES_VIDEO.items():
    TODAS_CONVERSIONES[origen] = destinos
for origen, destinos in CONVERSIONES_DOCUMENTOS.items():
    TODAS_CONVERSIONES[origen] = destinos
for origen, destinos in CONVERSIONES_COMPRESION.items():
    TODAS_CONVERSIONES[origen] = destinos


def obtener_extension(archivo):
    """Obtiene la extensión del archivo en minúsculas sin el punto."""
    return Path(archivo).suffix.lower().lstrip('.')


def listar_conversiones_posibles(extension_origen):
    """Lista todas las conversiones posibles desde una extensión dada."""
    extension_origen = extension_origen.lower().lstrip('.')
    if extension_origen in TODAS_CONVERSIONES:
        return TODAS_CONVERSIONES[extension_origen]
    return []


def cambiar_extension(archivo, nueva_extension, salir=False):
    """
    Cambia la extensión de un archivo.
    
    Args:
        archivo: Ruta del archivo original
        nueva_extension: Nueva extensión (sin punto)
        salir: Si es True, no realiza la conversión, solo muestra información
    
    Returns:
        Tuple(bool, str): (éxito, mensaje)
    """
    ruta_archivo = Path(archivo)
    
    if not ruta_archivo.exists():
        return False, f"Error: El archivo '{archivo}' no existe."
    
    extension_actual = obtener_extension(archivo)
    
    if not extension_actual:
        return False, f"Error: El archivo '{archivo}' no tiene extensión."
    
    # Verificar si la conversión es soportada
    conversiones_posibles = listar_conversiones_posibles(extension_actual)
    
    if not conversiones_posibles:
        return False, f"Error: La extensión '.{extension_actual}' no está soportada para conversión."
    
    if nueva_extension.lower() not in [ext.lower() for ext in conversiones_posibles]:
        return False, f"Error: No se puede convertir de '.{extension_actual}' a '.{nueva_extension}'.\nExtensiones disponibles: {', '.join(conversiones_posibles)}"
    
    # Generar nuevo nombre de archivo
    nuevo_nombre = ruta_archivo.stem + '.' + nueva_extension.lower()
    nueva_ruta = ruta_archivo.parent / nuevo_nombre
    
    if salir:
        return True, f"Se podría convertir '{archivo}' a '{nueva_ruta}'"
    
    # Verificar si el archivo de destino ya existe
    if nueva_ruta.exists():
        return False, f"Error: El archivo de destino '{nueva_ruta}' ya existe."
    
    # NOTA: Esta función solo cambia el nombre/extensión del archivo
    # Para una conversión real de formato, se necesitarían librerías específicas
    # (como PIL/Pillow para imágenes, ffmpeg para audio/video, etc.)
    
    try:
        # Renombrar el archivo (cambio de extensión)
        ruta_archivo.rename(nueva_ruta)
        return True, f"Éxito: '{archivo}' renombrado a '{nueva_ruta}'"
    except Exception as e:
        return False, f"Error al renombrar: {str(e)}"


def mostrar_info_conversiones():
    """Muestra toda la información sobre conversiones disponibles."""
    print("\n" + "="*60)
    print("CONVERSIONES DISPONIBLES POR CATEGORÍA")
    print("="*60)
    
    categorias = [
        ("IMÁGENES", CONVERSIONES_IMAGENES),
        ("AUDIO", CONVERSIONES_AUDIO),
        ("VIDEO", CONVERSIONES_VIDEO),
        ("DOCUMENTOS", CONVERSIONES_DOCUMENTOS),
        ("COMPRESIÓN", CONVERSIONES_COMPRESION),
    ]
    
    for nombre_cat, conversiones in categorias:
        print(f"\n{nombre_cat}:")
        print("-" * 40)
        for origen, destinos in sorted(conversiones.items()):
            print(f"  .{origen:8} → {', '.join(destinos)}")
    
    print("\n" + "="*60)


def main():
    parser = argparse.ArgumentParser(
        description='Cambiador de extensiones de archivos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  %(prog)s archivo.webp png          # Convierte archivo.webp a archivo.png
  %(prog)s imagen.svg ico            # Convierte imagen.svg a imagen.ico
  %(prog)s cancion.mp3 wav           # Convierte cancion.mp3 a cancion.wav
  %(prog)s video.mp4 avi             # Convierte video.mp4 a video.avi
  %(prog)s documento.pdf txt         # Convierte documento.pdf a documento.txt
  %(prog)s --info                    # Muestra todas las conversiones disponibles
  %(prog)s archivo.webp --listar     # Muestra conversiones posibles para webp
        """
    )
    
    parser.add_argument('archivo', nargs='?', help='Archivo a convertir')
    parser.add_argument('extension', nargs='?', help='Nueva extensión (sin punto)')
    parser.add_argument('--info', '-i', action='store_true', 
                       help='Mostrar todas las conversiones disponibles')
    parser.add_argument('--listar', '-l', action='store_true',
                       help='Listar conversiones posibles para una extensión')
    parser.add_argument('--dry-run', '-d', action='store_true',
                       help='Simular conversión sin realizarla')
    
    args = parser.parse_args()
    
    # Mostrar información de conversiones
    if args.info:
        mostrar_info_conversiones()
        return 0
    
    # Listar conversiones para una extensión específica
    if args.listar and args.archivo:
        extension = args.archivo.lower().lstrip('.')
        conversiones = listar_conversiones_posibles(extension)
        if conversiones:
            print(f"\nConversiones posibles desde .{extension}:")
            print(", ".join(conversiones))
        else:
            print(f"La extensión .{extension} no está soportada.")
        return 0
    
    # Validar argumentos para conversión
    if not args.archivo or not args.extension:
        parser.print_help()
        print("\nError: Debe especificar un archivo y una extensión de destino.")
        print("Use --info para ver todas las conversiones disponibles.")
        return 1
    
    # Realizar conversión
    exito, mensaje = cambiar_extension(
        args.archivo, 
        args.extension, 
        salir=args.dry_run
    )
    
    print(mensaje)
    return 0 if exito else 1


if __name__ == '__main__':
    sys.exit(main())
