<?php

require_once __DIR__ . "/config/dbConfig.php";
require_once __DIR__ . "/utils/utilsDb.php";

if (!isset($argv[1])) {
    echo "Укажи CSV-файл\n";
    exit;
}

$csvPath = $argv[1];
$fullPath = __DIR__ . "/storage/" . $csvPath;

if (!file_exists($fullPath)) {
    echo "Файл не найден: $fullPath\n";
    exit(1);
}

$file = fopen($fullPath, "r");

if ($file) {
    try {
        $dsn = "mysql:host=" . HOST . ";dbname=" . DATABASE . ";charset=utf8mb4";
        $pdo = new PDO($dsn, USER, PASSWORD);
        dbImport($pdo, $file);
    } catch (PDOException $e) {
        echo "Ошибка подключения к базе: " . $e->getMessage() . "\n";
    }
} else {
    echo "Не удалось открыть файл: $fullPath\n";
}
