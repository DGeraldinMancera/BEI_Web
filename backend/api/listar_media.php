<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, max-age=0');

$sections = [
    'quienes-somos' => 'img_quienes_somos',
    'cursos' => 'img_cursos',
    'instituto' => 'img_instituto',
    'recursos' => 'img_recursos',
    'metodologia' => 'img_metodologia',
    'inscripciones' => 'img_inscripciones',
    'contactenos' => 'img_contactenos',
    'examenes' => 'img_examenes',
    'horarios' => 'img_horarios',
];

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') {
    http_response_code(405);
    echo json_encode(['error' => 'Método no permitido.'], JSON_UNESCAPED_UNICODE);
    exit;
}

$section = $_GET['section'] ?? '';
if (!is_string($section) || !array_key_exists($section, $sections)) {
    http_response_code(400);
    echo json_encode(['error' => 'Sección inválida.'], JSON_UNESCAPED_UNICODE);
    exit;
}

$projectRoot = dirname(__DIR__, 2);
$assetRoot = $projectRoot . DIRECTORY_SEPARATOR . 'frontend' . DIRECTORY_SEPARATOR . 'assets';
$imageFolder = $sections[$section];
$imageDirectory = $assetRoot . DIRECTORY_SEPARATOR . 'img' . DIRECTORY_SEPARATOR . $imageFolder;
$videoDirectory = $assetRoot . DIRECTORY_SEPARATOR . 'video' . DIRECTORY_SEPARATOR . $section;
$imageExtensions = ['jpg', 'jpeg', 'png', 'webp', 'bmp', 'tif', 'tiff'];
$videoExtensions = ['mp4', 'webm', 'ogg', 'mov', 'm4v'];

$listFiles = static function (
    string $directory,
    array $extensions,
    string $urlPrefix,
    string $type,
    bool $required = true,
    int $minimumImageEdge = 200
): array {
    if (!is_dir($directory)) {
        if (!$required) {
            return [];
        }
        http_response_code(500);
        echo json_encode(['error' => 'Falta una carpeta requerida de medios.'], JSON_UNESCAPED_UNICODE);
        exit;
    }

    $files = glob($directory . DIRECTORY_SEPARATOR . '*');
    if ($files === false) {
        http_response_code(500);
        echo json_encode(['error' => 'No se pudo leer una carpeta de medios.'], JSON_UNESCAPED_UNICODE);
        exit;
    }

    $items = [];
    foreach ($files as $file) {
        if (!is_file($file)) {
            continue;
        }

        $extension = strtolower(pathinfo($file, PATHINFO_EXTENSION));
        if (!in_array($extension, $extensions, true)) {
            continue;
        }

        if ($type === 'image') {
            $dimensions = getimagesize($file);
            if ($dimensions !== false && ($dimensions[0] < $minimumImageEdge || $dimensions[1] < $minimumImageEdge)) {
                continue;
            }
        }

        $name = basename($file);
        $src = $urlPrefix . rawurlencode($name);
        if ($type === 'image') {
            $version = hash_file('sha256', $file);
            if ($version === false) {
                http_response_code(500);
                echo json_encode(['error' => 'No se pudo leer un archivo de imagen.'], JSON_UNESCAPED_UNICODE);
                exit;
            }
            $src .= '?v=' . $version;
        }
        $items[] = [
            'name' => $name,
            'src' => $src,
            'type' => $type,
        ];
    }

    usort($items, static fn (array $left, array $right): int => strnatcasecmp($left['name'], $right['name']));
    return $items;
};

$galleryFolders = [
    'quienes-somos' => ['img_quienes_somos', 'img_instituto'],
    'cursos' => ['img_cursos', 'img_inscripciones'],
    'recursos' => ['img_recursos'],
    'metodologia' => ['img_metodologia'],
    'contactenos' => ['img_contactenos'],
    'horarios' => ['img_horarios'],
];
$rootPhotoPatterns = [
    'quienes-somos' => '/^(?:instalaciones|quienessomos)/i',
    'cursos' => '/^cursos/i',
    'recursos' => '/^studyingadjectives/i',
    'metodologia' => '/^metodologia/i',
];
$nonPhotoImages = [
    'coloreslogo.png',
    'logonuevo.jpg',
    'qr_bei.png',
    'cropped-cropped-logo_1@3x.png',
    'cropped-fondo-bllanco-1-32x32.png',
    '9da99950a6e0d33223672c4904d2fad93211380240a9ec3bfb634c003e920815.png',
    '9da99950a6e0d33223672c4904d2fad93211380240a9ec3bfb634c003e920815(1).png',
    'emergencias-argentina-squarelogo-1582625605873-150x150.png',
    'checklist-clipboard-questionnaire-1622517.jpg',
    'checklist-test-check-1402461.jpg',
    'issue-notebook-diary-4949146.jpg',
    'telephone-booth-red-london-768610-qj1djj0oypsyqd5ufw3vu7umpowgi8iek9xx83ke0o.jpg',
];

if (array_key_exists($section, $galleryFolders)) {
    $rootImages = $listFiles(
        $projectRoot . DIRECTORY_SEPARATOR . 'img',
        $imageExtensions,
        '../../img/',
        'image',
        false,
        0
    );
    $seenImages = [];
    $images = [];
    foreach ($galleryFolders as $gallerySection => $folders) {
        $candidates = [];
        foreach ($folders as $folder) {
            $candidates = array_merge(
                $candidates,
                $listFiles(
                    $assetRoot . DIRECTORY_SEPARATOR . 'img' . DIRECTORY_SEPARATOR . $folder,
                    $imageExtensions,
                    '../../frontend/assets/img/' . rawurlencode($folder) . '/',
                    'image',
                    false,
                    0
                )
            );
        }

        if (isset($rootPhotoPatterns[$gallerySection])) {
            foreach ($rootImages as $rootImage) {
                if (preg_match($rootPhotoPatterns[$gallerySection], $rootImage['name']) === 1) {
                    $candidates[] = $rootImage;
                }
            }
        }

        foreach ($candidates as $candidate) {
            if (in_array(strtolower($candidate['name']), $nonPhotoImages, true)) {
                continue;
            }
            $query = [];
            parse_str((string) parse_url($candidate['src'], PHP_URL_QUERY), $query);
            $version = $query['v'] ?? $candidate['name'];
            if (isset($seenImages[$version])) {
                continue;
            }
            $seenImages[$version] = true;
            if ($gallerySection === $section) {
                $images[] = $candidate;
            }
        }

        if ($gallerySection === $section) {
            break;
        }
    }
} else {
    $images = $listFiles(
        $imageDirectory,
        $imageExtensions,
        '../../frontend/assets/img/' . rawurlencode($imageFolder) . '/',
        'image'
    );
}
$videos = $listFiles(
    $videoDirectory,
    $videoExtensions,
    '../../frontend/assets/video/' . rawurlencode($section) . '/',
    'video',
    false
);

echo json_encode(
    ['section' => $section, 'images' => $images, 'videos' => $videos],
    JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE | JSON_THROW_ON_ERROR
);
