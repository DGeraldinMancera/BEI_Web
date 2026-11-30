<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, max-age=0');
header('X-Content-Type-Options: nosniff');

function respond(int $status, array $payload): void
{
    http_response_code($status);
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'POST') {
    header('Allow: POST');
    respond(405, ['error' => 'Método no permitido.']);
}

$name = isset($_POST['name']) && is_string($_POST['name']) ? trim($_POST['name']) : '';
$phone = isset($_POST['phone']) && is_string($_POST['phone']) ? trim($_POST['phone']) : '';
$email = isset($_POST['email']) && is_string($_POST['email']) ? trim($_POST['email']) : '';
$interest = isset($_POST['interest']) && is_string($_POST['interest']) ? trim($_POST['interest']) : '';
$message = isset($_POST['message']) && is_string($_POST['message']) ? trim($_POST['message']) : '';
$website = isset($_POST['website']) && is_string($_POST['website']) ? trim($_POST['website']) : '';
$name = preg_replace('/\s+/u', ' ', $name) ?? '';
$phone = preg_replace('/\s+/', ' ', $phone) ?? '';

if ($website !== '') {
    respond(422, ['error' => 'No se pudo validar el envío. Revisá el formulario e intentá nuevamente.']);
}

if (
    strlen($name) < 2 || strlen($name) > 400 ||
    !preg_match('/^[0-9+\s().-]{8,30}$/', $phone) ||
    ($email !== '' && (strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL))) ||
    !in_array($interest, ['courses', 'placement', 'exams', 'schedules', 'fees', 'other'], true) ||
    strlen($message) < 5 || strlen($message) > 3600
) {
    respond(422, ['error' => 'Revisá tu nombre, teléfono y consulta; hay datos incompletos o inválidos.']);
}

$interestLabels = [
    'courses' => 'Cursos e inscripciones',
    'placement' => 'Nivelación',
    'exams' => 'Exámenes',
    'schedules' => 'Horarios',
    'fees' => 'Aranceles',
    'other' => 'Otra consulta',
];

$body = implode("\n", [
    'Nueva consulta desde el sitio web de British English Institute',
    '',
    'Nombre: ' . $name,
    'Teléfono / WhatsApp: ' . $phone,
    'Correo electrónico: ' . ($email !== '' ? $email : 'No informado'),
    'Motivo: ' . $interestLabels[$interest],
    '',
    'Consulta:',
    $message,
    '',
    'Fecha: ' . date(DATE_ATOM),
]);

$headers = [
    'From: British English Institute <no-reply@britishenglishinstitute.com>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
];
if ($email !== '') {
    $headers[] = 'Reply-To: ' . $email;
}

if (!mail('dgeraldinmancera@gmail.com', 'Consulta de la web de BEI', $body, implode("\r\n", $headers))) {
    error_log('No se pudo enviar una consulta de contacto de BEI mediante mail().');
    respond(503, ['error' => 'No pudimos enviar tu consulta en este momento. Probá por WhatsApp o intentá más tarde.']);
}

respond(200, ['ok' => true]);
