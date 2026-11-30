"""
Script de procesamiento de imágenes para BEI Web.
- Crea backup en img_backup antes de modificar
- Detecta rostros y ojos con OpenCV Haar Cascades y aplica desenfoque localizado SOLO en ojos/rostro
- Aplica mejora de calidad: sharpening, contraste, resolución web optimizada
- Procesa todas las imágenes de la carpeta img/
"""

import cv2
import numpy as np
import os
import shutil
from pathlib import Path

IMG_DIR = Path("img")
BACKUP_DIR = Path("img_backup")

# Cargar clasificadores Haar de OpenCV
FACE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
EYE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")


def crear_backup():
    """Crea una copia de respaldo de todas las imágenes en img_backup"""
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    imagenes = [f for f in IMG_DIR.iterdir() if f.is_file() and f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")]
    for img_path in imagenes:
        shutil.copy2(img_path, BACKUP_DIR / img_path.name)
    print(f"[BACKUP] {len(imagenes)} imágenes copiadas a {BACKUP_DIR}")


def detectar_y_pixelar_rostro_ojos(img):
    """
    Detecta rostros y ojos en la imagen y aplica pixelado localizado
    ÚNICAMENTE sobre las zonas de ojos y rostro.
    No toca ropa, fondos, objetos ni otras partes del cuerpo.
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = FACE_CASCADE.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    for (fx, fy, fw, fh) in faces:
        # Pixelar toda el área del rostro (incluye ojos, nariz, boca)
        face_roi = img[fy:fy+fh, fx:fx+fw]
        face_roi_small = cv2.resize(face_roi, (fw // 12, fh // 12), interpolation=cv2.INTER_LINEAR)
        face_roi_pixelated = cv2.resize(face_roi_small, (fw, fh), interpolation=cv2.INTER_NEAREST)
        img[fy:fy+fh, fx:fx+fw] = face_roi_pixelated

        # Detectar ojos dentro del rostro y pixelar con mayor intensidad
        face_gray = gray[fy:fy+fh, fx:fx+fw]
        eyes = EYE_CASCADE.detectMultiScale(face_gray, scaleFactor=1.1, minNeighbors=5, minSize=(15, 15))
        for (ex, ey, ew, eh) in eyes:
            # Pixelar solo el área del ojo
            eye_roi = img[fy+ey:fy+ey+eh, fx+ex:fx+ex+ew]
            eye_roi_small = cv2.resize(eye_roi, (max(1, ew // 10), max(1, eh // 10)), interpolation=cv2.INTER_LINEAR)
            eye_roi_pixelated = cv2.resize(eye_roi_small, (ew, eh), interpolation=cv2.INTER_NEAREST)
            img[fy+ey:fy+ey+eh, fx+ex:fx+ex+ew] = eye_roi_pixelated

    return img


def mejorar_calidad(img):
    """
    Aplica mejora de calidad visual:
    - Sharpening para nitidez
    - Ajuste de contraste (CLAHE en canal L de LAB)
    - Resolución web optimizada (máximo 1600px en el lado más largo)
    """
    # --- Sharpening ---
    kernel = np.array([[-1, -1, -1],
                       [-1,  9, -1],
                       [-1, -1, -1]])
    img_sharp = cv2.filter2D(img, -1, kernel)

    # --- Contraste con CLAHE en espacio LAB ---
    lab = cv2.cvtColor(img_sharp, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l_eq = clahe.apply(l)
    lab_eq = cv2.merge((l_eq, a, b))
    img_eq = cv2.cvtColor(lab_eq, cv2.COLOR_LAB2BGR)

    # --- Redimensionar para web (máx 1600px lado largo, manteniendo aspecto) ---
    h, w = img_eq.shape[:2]
    max_dim = 1600
    if max(h, w) > max_dim:
        if h > w:
            new_h = max_dim
            new_w = int(w * (max_dim / h))
        else:
            new_w = max_dim
            new_h = int(h * (max_dim / w))
        img_eq = cv2.resize(img_eq, (new_w, new_h), interpolation=cv2.INTER_AREA)

    return img_eq


def procesar_imagen(img_path):
    """Procesa una sola imagen: backup + privacidad + mejora de calidad"""
    img = cv2.imread(str(img_path))
    if img is None:
        print(f"[ERROR] No se pudo leer: {img_path}")
        return False

    # 1. Privacidad: pixelar rostro y ojos
    img = detectar_y_pixelar_rostro_ojos(img)

    # 2. Mejora de calidad
    img = mejorar_calidad(img)

    # 3. Guardar (sobrescribir original)
    ext = img_path.suffix.lower()
    if ext in (".jpg", ".jpeg"):
        cv2.imwrite(str(img_path), img, [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif ext == ".png":
        cv2.imwrite(str(img_path), img, [cv2.IMWRITE_PNG_COMPRESSION, 6])
    elif ext == ".webp":
        cv2.imwrite(str(img_path), img, [cv2.IMWRITE_WEBP_QUALITY, 85])
    else:
        cv2.imwrite(str(img_path), img)

    print(f"[OK] Procesado: {img_path.name}")
    return True


def main():
    print("=" * 60)
    print("PROCESAMIENTO DE IMÁGENES BEI WEB")
    print("=" * 60)

    # Paso 1: Backup
    crear_backup()

    # Paso 2: Procesar todas las imágenes de img/
    imagenes = [f for f in IMG_DIR.iterdir()
                if f.is_file() and f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")]

    if not imagenes:
        print("[AVISO] No se encontraron imágenes en img/")
        return

    print(f"\n[PROCESANDO] {len(imagenes)} imágenes encontradas...\n")
    exitosos = 0
    for img_path in imagenes:
        if procesar_imagen(img_path):
            exitosos += 1

    print(f"\n[RESUMEN] {exitosos}/{len(imagenes)} imágenes procesadas correctamente")
    print(f"[BACKUP] Copias originales en: {BACKUP_DIR.absolute()}")
    print("=" * 60)


if __name__ == "__main__":
    main()