<?php
/**
 * Generador de índice multimedia dinámico para BEI Web
 * Usa PHP glob()/scandir() para Hostinger y genera JSON/JS para vista previa local
 */

$projectRoot = __DIR__ . '/..';
$imgRoot = $projectRoot . '/img';
$frontendDir = $projectRoot . '/frontend';
$assetsDir = dirname($frontendDir) . '/assets';
$mediaIndexPath = $frontendDir . '/data/media-index.json';

// Definir secciones y sus carpetas correspondientes
$SECTION_FOLDERS = [
    'inicio' => 'img_inicio',
    'cursos' => 'img_cursos',
    'metodologia' => 'img_metodologia',
    'eventos' => 'img_eventos',
    'nosotros' => 'img_nosotros',
    'recursos' => 'img_recursos',
];

$IMAGE_EXTENSIONS = ['jpg', 'jpeg', 'png', 'webp'];

// Función para obtener imágenes de una carpeta
function getImagesFromFolder($folderPath, $extensions) {
    $images = [];
    
    if (!is_dir($folderPath)) {
        return $images;
    }
    
    // Usar scandir para compatibilidad con Hostinger
    $files = scandir($folderPath);
    
    foreach ($files as $file) {
        if ($file === '.' || $file === '..') {
            continue;
        }
        
        $filePath = $folderPath . '/' . $file;
        
        if (!is_file($filePath)) {
            continue;
        }
        
        $ext = strtolower(pathinfo($filePath, PATHINFO_EXTENSION));
        
        if (in_array($ext, $extensions)) {
            $images[] = [
                'name' => $file,
                'src' => $filePath
            ];
        }
    }
    
    // Ordenar por nombre
    sort($images);
    
    return $images;
}

// Generar índice por sección
$manifest = ['images' => [], 'videos' => []];

foreach ($SECTION_FOLDERS as $section => $folderName) {
    $folder = $imgRoot . '/' . $folderName;
    $sectionImages = getImagesFromFolder($folder, $IMAGE_EXTENSIONS);
    
    // Agregar imágenes con rutas relativas para web
    foreach ($sectionImages as $img) {
        $relativePath = substr($img['src'], strlen($imgRoot) + 1);
        $manifest['images'][$section][] = [
            'name' => $img['name'],
            'src' => 'assets/img/' . $folderName . '/' . $img['name']
        ];
    }
}

// Agregar fotos raíz (imágenes en la carpeta img/ que no están en subcarpetas)
$rootPhotos = getImagesFromFolder($imgRoot, $IMAGE_EXTENSIONS);

// Mover fotos raíz a secciones correspondientes basándose en nombres
$ROOT_PHOTO_SECTIONS = [
    'eventos' => '/^(?:instalaciones|halloween)/i',
    'nosotros' => '/^quienessomos/i',
    'cursos' => '/^cursos/i',
    'metodologia' => '/^metodologia/i',
];

foreach ($ROOT_PHOTO_SECTIONS as $section => $pattern) {
    foreach ($rootPhotos as $img) {
        if (preg_match($pattern, $img['name'])) {
            $alreadyExists = false;
            foreach ($manifest['images'][$section] ?? [] as $existing) {
                if ($existing['name'] === $img['name']) {
                    $alreadyExists = true;
                    break;
                }
            }
            if (!$alreadyExists) {
                $relativePath = substr($img['src'], strlen($imgRoot) + 1);
                $manifest['images'][$section][] = [
                    'name' => $img['name'],
                    'src' => 'assets/img/' . $folderName . '/' . $img['name']
                ];
            }
        }
    }
}

// Cache-busting: agregar hash de versión a cada fuente
foreach ($manifest['images'] as $section => &$sectionImages) {
    foreach ($sectionImages as &$img) {
        $version = 'v' . hash_file('md5', $img['src']);
        $img['src'] = str_replace('?v=', '', $img['src']);
        $img['src'] .= ($img['src'] ? '&' : '?') . $version;
    }
}

// Eliminar la sección de videos por ahora (no hay carpetas de video en este proyecto)
$manifest['videos'] = [];

// Escribir el índice JSON
$jsonPath = $frontendDir . '/data/media-index.json';
$jsonDir = dirname($jsonPath);
if (!is_dir($jsonDir)) {
    mkdir($jsonDir, 0755, true);
}

file_put_contents($jsonPath, json_encode($manifest, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));

echo "Índice multimedia generado: $jsonPath\n";
echo "Secciones procesadas: " . implode(', ', array_keys($manifest['images'])) . "\n";