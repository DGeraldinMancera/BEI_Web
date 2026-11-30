#!/usr/bin/env python3
"""
Generador de índice multimedia dinámico para BEI Web.
Usa lógica similar a PHP glob()/scandir() para compatibilidad con Hostinger
y genera JSON/JS para vista previa local.
"""

import os
import json
import re
import hashlib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMG_ROOT = PROJECT_ROOT / "img"  # C:\Users\chris\Desktop\bei-web-2026\img
FRONTEND_DIR = PROJECT_ROOT / "frontend"
ASSETS_DIR = PROJECT_ROOT / "assets"
MEDIA_INDEX_PATH = FRONTEND_DIR / "media-index.json"

# Definir secciones y sus carpetas correspondientes DENTRO de img/
SECTION_FOLDERS = {
    "inicio": "inicio",
    "cursos": "cursos",
    "metodologia": "metodologia",
    "eventos": "eventos",
    "nosotros": "nosotros",
    "recursos": "recursos",
}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def get_images_from_folder(folder_path, extensions):
    """Obtiene imágenes de una carpeta usando lógica similar a scandir()."""
    images = []
    
    if not os.path.isdir(folder_path):
        return images
    
    try:
        files = os.listdir(folder_path)
    except:
        return images
    
    for file in files:
        if file in ('.', '..'):
            continue
        
        file_path = os.path.join(folder_path, file)
        
        if not os.path.isfile(file_path):
            continue
        
        ext = os.path.splitext(file)[1].lower()
        
        if ext in extensions:
            images.append({
                'name': file,
                'src': file_path
            })
    
    images.sort(key=lambda x: x['name'])
    
    return images


# Generar índice por sección
manifest = {"images": {}, "videos": []}

# Obtener imágenes de cada subcarpeta dentro de img/
for section, folder_name in SECTION_FOLDERS.items():
    folder = str(IMG_ROOT / folder_name)
    section_images = get_images_from_folder(folder, [ext.lower() for ext in IMAGE_EXTENSIONS])
    
    relative_images = []
    for img in section_images:
        # RUTA RELATIVA desde la raíz del proyecto (no desde data/)
        # Los activos están en: proyecto/assets/img/cursos/archivo.jpg
        # Cuando el servidor sirve /index.html, assets/img/... se resuelve correctamente
        web_path = f"assets/img/{folder_name}/{img['name']}"
        relative_images.append({
            'name': img['name'],
            'src': web_path
        })
    
    manifest["images"][section] = relative_images

# Agregar fotos raíz (imágenes en la carpeta img/ que no están en subcarpetas)
root_photos = get_images_from_folder(str(IMG_ROOT), [ext.lower() for ext in IMAGE_EXTENSIONS])

# Patrón para asignar fotos raíz a secciones
ROOT_PHOTO_SECTIONS = {
    "eventos": r"^(?:instalaciones|halloween)",
    "nosotros": r"^quienessomos",
    "cursos": r"^cursos",
    "metodologia": r"^metodologia",
}

for section in ROOT_PHOTO_SECTIONS:
    if section not in manifest["images"]:
        manifest["images"][section] = []

for section, pattern in ROOT_PHOTO_SECTIONS.items():
    for img in root_photos:
        if re.match(pattern, img['name']):
            already_exists = False
            for existing in manifest["images"][section]:
                if existing['name'] == img['name']:
                    already_exists = True
                    break
            if not already_exists:
                web_path = f"assets/img/{section}/{img['name']}"
                manifest["images"][section].append({
                    'name': img['name'],
                    'src': web_path
                })

# Cache-busting: agregar hash de versión a cada fuente
# IMPORTANTE: Formato CORRECTO ?v=hash (SIN espacio antes de v=)
for section, section_images in manifest["images"].items():
    for img_info in section_images:
        version = hashlib.md5(img_info['src'].encode()).hexdigest()[:12]
        # FIX: No hay espacio entre ? y v=
        sep = '?' if '?' not in img_info['src'] else '&'
        img_info['src'] = f"{img_info['src']}{sep}v={version}"

# Escribir el índice JSON
MEDIA_INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
with open(MEDIA_INDEX_PATH, 'w', encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print(f"Índice multimedia generado: {MEDIA_INDEX_PATH}")
print(f"Secciones procesadas: {', '.join(manifest['images'].keys())}")
for section, images in manifest["images"].items():
    print(f"  {section}: {len(images)} imágenes")
    for img in images:
        print(f"    {img['name']}: {img['src']}")