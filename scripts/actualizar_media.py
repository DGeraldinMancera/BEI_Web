#!/usr/bin/env python3
"""Rebuild the local media index without modifying image or video files."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
VIDEO_EXTENSIONS = {".mp4", ".webm", ".ogg", ".mov", ".m4v"}
JPEG_FRAME_MARKERS = {
    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
}
THUMBNAIL_SIZE = re.compile(r"[-_](\d+)x(\d+)(?=\.[^.]+$)", re.IGNORECASE)
MINIMUM_IMAGE_EDGE = 200
SECTION_FOLDERS = {
    "quienes-somos": "img_quienes_somos",
    "cursos": "img_cursos",
    "instituto": "img_instituto",
    "recursos": "img_recursos",
    "metodologia": "img_metodologia",
    "inscripciones": "img_inscripciones",
    "contactenos": "img_contactenos",
    "examenes": "img_examenes",
    "horarios": "img_horarios",
}
NON_PHOTO_IMAGES = {"coloreslogo.png", "logonuevo.jpg", "qr_bei.png"}
NON_PHOTO_IMAGES.update(
    {
        "cropped-cropped-logo_1@3x.png",
        "cropped-fondo-bllanco-1-32x32.png",
        "9da99950a6e0d33223672c4904d2fad93211380240a9ec3bfb634c003e920815.png",
        "9da99950a6e0d33223672c4904d2fad93211380240a9ec3bfb634c003e920815(1).png",
        "emergencias-argentina-squarelogo-1582625605873-150x150.png",
        "checklist-clipboard-questionnaire-1622517.jpg",
        "checklist-test-check-1402461.jpg",
        "issue-notebook-diary-4949146.jpg",
        "telephone-booth-red-london-768610-qj1djj0oypsyqd5ufw3vu7umpowgi8iek9xx83ke0o.jpg",
    }
)
GALLERY_FOLDERS = {
    "quienes-somos": ("img_quienes_somos", "img_instituto"),
    "cursos": ("img_cursos", "img_inscripciones"),
    "recursos": ("img_recursos",),
    "metodologia": ("img_metodologia",),
    "contactenos": ("img_contactenos",),
    "horarios": ("img_horarios",),
}
ROOT_PHOTO_SECTIONS = {
    "quienes-somos": re.compile(r"^(?:instalaciones|quienessomos)", re.IGNORECASE),
    "cursos": re.compile(r"^cursos", re.IGNORECASE),
    "recursos": re.compile(r"^studyingadjectives", re.IGNORECASE),
    "metodologia": re.compile(r"^metodologia", re.IGNORECASE),
}


def image_dimensions(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as image_file:
        header = image_file.read(30)
        if header.startswith(b"\x89PNG\r\n\x1a\n"):
            return int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")
        if header.startswith(b"BM") and len(header) >= 26:
            width = abs(int.from_bytes(header[18:22], "little", signed=True))
            height = abs(int.from_bytes(header[22:26], "little", signed=True))
            return width, height
        if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
            chunk_type = header[12:16]
            if chunk_type == b"VP8X" and len(header) >= 30:
                width = int.from_bytes(header[24:27], "little") + 1
                height = int.from_bytes(header[27:30], "little") + 1
                return width, height
            if chunk_type == b"VP8 " and len(header) >= 30:
                width = int.from_bytes(header[26:28], "little") & 0x3FFF
                height = int.from_bytes(header[28:30], "little") & 0x3FFF
                return width, height
            if chunk_type == b"VP8L" and len(header) >= 25:
                dimensions = int.from_bytes(header[21:25], "little")
                width = (dimensions & 0x3FFF) + 1
                height = ((dimensions >> 14) & 0x3FFF) + 1
                return width, height
        if not header.startswith(b"\xff\xd8"):
            return None

        image_file.seek(2)
        while True:
            marker_start = image_file.read(1)
            if not marker_start:
                return None
            if marker_start != b"\xff":
                continue

            marker_bytes = image_file.read(1)
            while marker_bytes == b"\xff":
                marker_bytes = image_file.read(1)
            if not marker_bytes:
                return None

            marker = marker_bytes[0]
            if marker in {0xD8, 0xD9, 0x01} or 0xD0 <= marker <= 0xD7:
                continue

            length_bytes = image_file.read(2)
            if len(length_bytes) != 2:
                return None
            segment_length = int.from_bytes(length_bytes, "big")
            if marker in JPEG_FRAME_MARKERS and segment_length >= 7:
                frame = image_file.read(5)
                if len(frame) != 5:
                    return None
                height = int.from_bytes(frame[1:3], "big")
                width = int.from_bytes(frame[3:5], "big")
                return width, height
            if segment_length < 2:
                return None
            image_file.seek(segment_length - 2, os.SEEK_CUR)


def media_items(
    directory: Path,
    extensions: set[str],
    relative_to: Path,
    *,
    minimum_image_edge: int = 0,
    cache_bust: bool = False,
) -> list[dict[str, str]]:
    items = []
    if not directory.exists():
        return items

    for path in sorted(directory.rglob("*"), key=lambda item: str(item).casefold()):
        if path.is_file() and path.suffix.lower() in extensions:
            if minimum_image_edge:
                dimensions = image_dimensions(path)
                if dimensions and min(dimensions) < minimum_image_edge:
                    continue
                size_match = THUMBNAIL_SIZE.search(path.name)
                if size_match and min(int(size_match[1]), int(size_match[2])) < minimum_image_edge:
                    continue

            relative_path = Path(os.path.relpath(path, start=relative_to)).as_posix()
            source = "/".join(quote(part) for part in relative_path.split("/"))
            if cache_bust:
                version = hashlib.sha256(path.read_bytes()).hexdigest()[:12]
                source = f"{source}?v={version}"
            items.append(
                {
                    "name": path.name,
                    "src": source,
                }
            )
    return items


def write_manifest(project_root: Path) -> Path:
    frontend = project_root / "frontend"
    assets = frontend / "assets"
    image_root = assets / "img"
    images = {}

    for section, folder_name in SECTION_FOLDERS.items():
        folder = image_root / folder_name
        if not folder.is_dir():
            raise FileNotFoundError(f"Falta la carpeta multimedia requerida: {folder}")
        images[section] = media_items(
            folder,
            IMAGE_EXTENSIONS,
            frontend / "data",
            minimum_image_edge=MINIMUM_IMAGE_EDGE,
            cache_bust=True,
        )

    root_photos = media_items(
        project_root / "img",
        IMAGE_EXTENSIONS,
        frontend / "data",
        cache_bust=True,
    )
    seen_versions = set()
    for section, folder_names in GALLERY_FOLDERS.items():
        section_photos = []
        candidates = []
        for folder_name in folder_names:
            candidates.extend(
                media_items(
                    image_root / folder_name,
                    IMAGE_EXTENSIONS,
                    frontend / "data",
                    cache_bust=True,
                )
            )

        root_pattern = ROOT_PHOTO_SECTIONS.get(section)
        if root_pattern:
            candidates.extend(item for item in root_photos if root_pattern.match(item["name"]))

        for item in candidates:
            if item["name"].casefold() in NON_PHOTO_IMAGES:
                continue
            version = item["src"].rsplit("v=", 1)[-1]
            if version in seen_versions:
                continue
            seen_versions.add(version)
            section_photos.append(item)
        images[section] = section_photos

    videos = {
        section: media_items(assets / "video" / section, VIDEO_EXTENSIONS, frontend / "data")
        for section in SECTION_FOLDERS
    }
    manifest_path = frontend / "data" / "media-index.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(
        json.dumps({"images": images, "videos": videos}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return manifest_path


def main() -> int:
    project_root = Path(__file__).resolve().parents[1]
    manifest_path = write_manifest(project_root)
    print(f"Índice multimedia actualizado: {manifest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
