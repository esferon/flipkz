<?php

function dbImport(PDO $pdo, $csvFile): void
{
    if (!$csvFile) {
        echo 'Ошибка открытия файла CSV';
        return;
    }

    fgetcsv($csvFile);

    $batchSize = 500;
    $batch = [];

    try {
        $pdo->beginTransaction();

        while (($row = fgetcsv($csvFile)) !== false) {
            if (empty($row[0]) || empty($row[1])) {
                continue;
            }

            $batch[] = $row;

            if (count($batch) === $batchSize) {
                insertBatch($pdo, $batch);
                $batch = [];
            }
        }

        if (!empty($batch)) {
            insertBatch($pdo, $batch);
        }

        $pdo->commit();
        echo 'Импортирование пользователей завершено';
    } catch (PDOException $e) {
        $pdo->rollBack();
        echo 'Ошибка при импорте: ' . $e->getMessage();
    } finally {
        fclose($csvFile);
    }
}

function insertBatch(PDO $pdo, array $batch): void
{
    $placeholders = implode(',', array_fill(0, count($batch), '(?, ?)'));
    $sql = "INSERT IGNORE INTO users (name, email) VALUES " . $placeholders;

    $values = [];
    foreach ($batch as [$name, $email]) {
        $values[] = $name;
        $values[] = $email;
    }

    try {
        $stmt = $pdo->prepare($sql);
        $stmt->execute($values);
    } catch (PDOException $e) {
        echo 'Не удалось добавить пользователей: ' . $e->getMessage();
    }
}