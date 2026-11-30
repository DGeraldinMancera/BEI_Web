# British English Institute

Sitio modular sin compilación: HTML, CSS y JavaScript en el frontend; JSON para probar localmente y PHP/MySQL para el alojamiento compartido de Hostinger. El contenido estructurado está en `frontend/data/content.json`.

## Probar en Windows

1. Abrí el proyecto en VS Code e iniciá Live Server desde `frontend/index.html` (o desde `index.html` en la raíz).
2. No hace falta XAMPP: las páginas leen contenido y el índice multimedia desde JSON. El endpoint PHP se usa cuando se publica con PHP.
3. Las fotos y videos se leen de sus carpetas; cargá las fotos ya preparadas para publicar en `frontend/assets/img/img_*`. Las galerías distribuyen por tema las fotos de esas carpetas y las fotografías de `img/` (incluidas las disponibles en la referencia publicada), evitando mostrar la misma imagen en más de una página. Los logotipos y el QR se excluyen porque no son fotografías. Para actualizar el índice local después de agregar o quitar archivos multimedia:

   ```powershell
   python scripts/actualizar_media.py
   ```

   Este script solo reconstruye `frontend/data/media-index.json`; no modifica las fotos ni los videos. Cada foto lleva una versión basada en su contenido para que el navegador cargue los cambios al reemplazarla.

## Publicar en Hostinger

1. Subí el proyecto respetando la estructura de carpetas. `index.html` abre `frontend/index.html`.
2. Importá `database/schema.sql` desde phpMyAdmin en la base de datos que te asignó Hostinger.
3. Copiá `config/local.example.php` como `config/local.php` y completá las credenciales de Hostinger, o configurá `BEI_DB_HOST`, `BEI_DB_NAME`, `BEI_DB_USER` y `BEI_DB_PASS`. El archivo con credenciales está excluido de Git.
4. `backend/api/contenido.php` lee horarios y recursos desde MySQL; los cursos se mantienen en `frontend/data/content.json`. `backend/api/listar_media.php` asigna las imágenes de las carpetas `img_*` y las fotos de `img/` a galerías temáticas sin repetirlas entre páginas; los videos se leen de `frontend/assets/video/<sección>/`. En desarrollo local, después de agregar archivos multimedia ejecutá `python scripts/actualizar_media.py` para actualizar el índice JSON. Cada página ubica su galería después de la introducción y antes del contenido restante, con un formato visual acorde a la sección. En Cursos, los dos videos se destacan sobre un carrusel exclusivo de fotos. Los filtros y el lightbox se activan al cargar esos medios.
5. La página de contacto no tiene formulario: ofrece acceso directo por teléfono y WhatsApp, y conserva el enlace de correo electrónico como información de contacto.

La carpeta `referencia_actual/` se conserva sin modificaciones como fuente de estudio. Las fotografías del sitio final son copias; cargá allí las versiones ya listas para publicar.

El cursor estacional se activa automáticamente en octubre (calabaza) y diciembre (Papá Noel). Para previsualizarlo en otro mes, abrí una página con `?cursor=halloween` o `?cursor=christmas`. Todas las páginas incluyen un botón flotante para volver al inicio después de desplazarse.
