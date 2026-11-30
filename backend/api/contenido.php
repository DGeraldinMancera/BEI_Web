<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, max-age=0');

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'GET') {
    http_response_code(405);
    echo json_encode(['error' => 'Método no permitido.'], JSON_UNESCAPED_UNICODE);
    exit;
}

$pdo = require dirname(__DIR__, 2) . DIRECTORY_SEPARATOR . 'config' . DIRECTORY_SEPARATOR . 'database.php';

$schedules = $pdo->query(
    'SELECT course_name, days_and_times, source_year FROM schedules
     WHERE source_year = (SELECT MAX(source_year) FROM schedules)
     ORDER BY id'
)->fetchAll();
$resources = $pdo->query(
    'SELECT name, description FROM learning_resources ORDER BY id'
)->fetchAll();

echo json_encode(
    [
        'schedules' => $schedules,
        'learningResources' => $resources,
    ],
    JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE | JSON_THROW_ON_ERROR
);
