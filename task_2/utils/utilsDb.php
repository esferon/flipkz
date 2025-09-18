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

    $totalRows = 0;
    $insertedRows = 0;
    $skippedRows = 0;

    try {
        $pdo->beginTransaction();

        while (($row = fgetcsv($csvFile)) !== false) {
            $totalRows++;

            if (empty($row[0]) || empty($row[1])) {
                $skippedRows++;
                continue;
            }

            $batch[] = $row;

            if (count($batch) === $batchSize) {
                $insertedRows += insertBatch($pdo, $batch);
                $batch = [];
            }
        }

        if (!empty($batch)) {
            $insertedRows += insertBatch($pdo, $batch);
        }

        $pdo->commit();

        echo "Импорт завершён\n";
        echo "Всего строк в файле: $totalRows\n";
        echo "Добавлено пользователей: $insertedRows\n";
        echo "Пропущено (дубликаты или пустые): " . ($totalRows - $insertedRows) . "\n";
    } catch (PDOException $e) {
        $pdo->rollBack();
        echo "Ошибка при импорте: " . $e->getMessage() . "\n";
    } finally {
        fclose($csvFile);
    }
}

function insertBatch(PDO $pdo, array $batch): int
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
        return $stmt->rowCount();
    } catch (PDOException $e) {
        echo "Не удалось добавить пользователей: " . $e->getMessage() . "\n";
        return 0;
    }
}