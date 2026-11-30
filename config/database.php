<?php
declare(strict_types=1);

$localConfigPath = __DIR__ . DIRECTORY_SEPARATOR . 'local.php';
$localConfig = [];
if (is_file($localConfigPath)) {
    $loadedConfig = require $localConfigPath;
    if (!is_array($loadedConfig)) {
        throw new RuntimeException('config/local.php debe devolver un arreglo de configuración.');
    }
    $localConfig = $loadedConfig;
}

$host = (string) ($localConfig['host'] ?? (getenv('BEI_DB_HOST') ?: 'localhost'));
$database = (string) ($localConfig['database'] ?? (getenv('BEI_DB_NAME') ?: ''));
$username = (string) ($localConfig['username'] ?? (getenv('BEI_DB_USER') ?: ''));
$password = (string) ($localConfig['password'] ?? (getenv('BEI_DB_PASS') ?: ''));

if ($database === '' || $username === '') {
    throw new RuntimeException('Configura BEI_DB_NAME y BEI_DB_USER antes de conectar a MySQL.');
}

$dsn = sprintf('mysql:host=%s;dbname=%s;charset=utf8mb4', $host, $database);

return new PDO($dsn, $username, $password, [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES => false,
]);
