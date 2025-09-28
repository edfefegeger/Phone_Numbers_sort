#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для сравнения номеров телефонов из двух файлов
Создает файлы с совпадениями и остатками
"""

import os
import time
from typing import Set, Dict, Tuple


def read_file1_numbers(filename: str) -> Set[str]:
    """Читает номера из файла 1 (только номера)"""
    numbers = set()
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if line and line.isdigit():
                    numbers.add(line)
                elif line:
                    print(f"Предупреждение: некорректный номер в строке {line_num}: {line}")
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден")
        return set()
    except Exception as e:
        print(f"Ошибка при чтении файла {filename}: {e}")
        return set()
    
    print(f"Загружено номеров из файла 1: {len(numbers)}")
    return numbers


def read_file2_numbers(filename: str) -> Dict[str, str]:
    """Читает номера из файла 2 (номер или номер|имя)"""
    numbers = {}
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                
                # Проверяем формат: номер|имя или просто номер
                if '|' in line:
                    parts = line.split('|', 1)
                    if len(parts) == 2:
                        number = parts[0].strip()
                        name = parts[1].strip()
                        if number.isdigit():
                            numbers[number] = name
                        else:
                            print(f"Предупреждение: некорректный номер в строке {line_num}: {number}")
                    else:
                        print(f"Предупреждение: некорректный формат в строке {line_num}: {line}")
                else:
                    # Только номер
                    if line.isdigit():
                        numbers[line] = ""
                    else:
                        print(f"Предупреждение: некорректный номер в строке {line_num}: {line}")
                        
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден")
        return {}
    except Exception as e:
        print(f"Ошибка при чтении файла {filename}: {e}")
        return {}
    
    print(f"Загружено номеров из файла 2: {len(numbers)}")
    return numbers


def process_files(file1_path: str, file2_path: str, output_dir: str = ".") -> Tuple[int, int, float]:
    """
    Основная функция обработки файлов
    Возвращает: (количество совпадений, количество остатков, время выполнения)
    """
    print("Начинаем обработку файлов...")
    start_time = time.time()
    
    # Создаем выходную директорию если не существует
    os.makedirs(output_dir, exist_ok=True)
    
    # Читаем файлы
    print("Загрузка файла 1...")
    file1_numbers = read_file1_numbers(file1_path)
    if not file1_numbers:
        print("Файл 1 пуст или не удалось загрузить")
        return 0, 0, 0
    
    print("Загрузка файла 2...")
    file2_numbers = read_file2_numbers(file2_path)
    if not file2_numbers:
        print("Файл 2 пуст или не удалось загрузить")
        return 0, 0, 0
    
    # Находим пересечения (эффективно через set intersection)
    print("Поиск совпадений...")
    matches = file1_numbers & set(file2_numbers.keys())  # Пересечение множеств
    remainders = file1_numbers - matches  # Разность множеств
    
    print(f"Найдено совпадений: {len(matches)}")
    print(f"Остатков: {len(remainders)}")
    
    # Записываем результаты
    print("Сохранение результатов...")
    
    # Файл 1-1 (совпадения)
    output_matches = os.path.join(output_dir, "файл 1-1.txt")
    with open(output_matches, 'w', encoding='utf-8') as f:
        for number in sorted(matches):
            name = file2_numbers[number]
            if name:
                f.write(f"{number}|{name}\n")
            else:
                f.write(f"{number}\n")
    
    # Файл 1-2 (остатки)
    output_remainders = os.path.join(output_dir, "файл 1-2.txt")
    with open(output_remainders, 'w', encoding='utf-8') as f:
        for number in sorted(remainders):
            f.write(f"{number}\n")
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    # Статистика
    print(f"\nРЕЗУЛЬТАТЫ:")
    print(f"Время выполнения: {execution_time:.2f} секунд")
    print(f"Скорость обработки: {(len(file1_numbers) + len(file2_numbers)) / execution_time:.0f} номеров/сек")
    print(f"Совпадений найдено: {len(matches)}")
    print(f"Остатков: {len(remainders)}")
    print(f"Файлы созданы: {output_matches}, {output_remainders}")
    
    return len(matches), len(remainders), execution_time


import os
import time
from typing import Set, Dict, Tuple
import tkinter as tk
from tkinter import filedialog
def main():
    """Главная функция с выбором файлов в проводнике"""
    print("=== ОБРАБОТЧИК НОМЕРОВ ТЕЛЕФОНОВ ===\n")

    # Инициализация Tkinter (без главного окна)
    root = tk.Tk()
    root.withdraw()

    # Выбор первого файла
    print("Выберите файл 1:")
    file1_path = filedialog.askopenfilename(
        title="Выберите файл 1",
        filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
    )
    if not file1_path:
        print("Файл 1 не выбран. Выход.")
        return

    # Выбор второго файла
    print("Выберите файл 2:")
    file2_path = filedialog.askopenfilename(
        title="Выберите файл 2",
        filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
    )
    if not file2_path:
        print("Файл 2 не выбран. Выход.")
        return

    # Выбор директории для результатов (необязательно)
    print("Выберите папку для сохранения результатов:")
    output_dir = filedialog.askdirectory(
        title="Выберите папку для сохранения результатов"
    )
    if not output_dir:
        output_dir = os.getcwd()  # текущая папка

    # Запускаем обработку
    process_files(file1_path, file2_path, output_dir)


if __name__ == "__main__":
    main()


# ДОПОЛНИТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ РАБОТЫ С БОЛЬШИМИ ФАЙЛАМИ

def process_large_files_chunked(file1_path: str, file2_path: str, chunk_size: int = 1000000):
    """
    Обработка очень больших файлов по частям (если не хватает RAM)
    chunk_size - количество строк для обработки за раз
    """
    print(f"Обработка больших файлов по частям (chunk_size={chunk_size})")
    
    # Сначала загружаем меньший файл полностью
    file1_numbers = read_file1_numbers(file1_path)
    
    matches = set()
    
    # Обрабатываем файл 2 по частям
    with open(file2_path, 'r', encoding='utf-8') as f:
        chunk_numbers = {}
        line_count = 0
        
        for line in f:
            line = line.strip()
            if not line:
                continue
                
            # Парсим строку
            if '|' in line:
                parts = line.split('|', 1)
                if len(parts) == 2:
                    number = parts[0].strip()
                    name = parts[1].strip()
                    if number.isdigit():
                        chunk_numbers[number] = name
            else:
                if line.isdigit():
                    chunk_numbers[line] = ""
            
            line_count += 1
            
            # Обрабатываем chunk когда достигли лимита
            if line_count >= chunk_size:
                chunk_matches = file1_numbers & set(chunk_numbers.keys())
                matches.update(chunk_matches)
                chunk_numbers.clear()
                line_count = 0
                print(f"Обработано chunks, найдено совпадений: {len(matches)}")
        
        # Обрабатываем последний chunk
        if chunk_numbers:
            chunk_matches = file1_numbers & set(chunk_numbers.keys())
            matches.update(chunk_matches)
    
    # Создаем результирующие файлы
    remainders = file1_numbers - matches
    
    print(f"Итого совпадений: {len(matches)}")
    print(f"Итого остатков: {len(remainders)}")
    
    return matches, remainders


def create_test_files():
    """Создает тестовые файлы для демонстрации"""
    # Файл 1 - простые номера
    with open("тест_файл_1.txt", 'w', encoding='utf-8') as f:
        for i in range(79000000000, 79000001000):
            f.write(f"{i}\n")
    
    # Файл 2 - номера с именами
    with open("тест_файл_2.txt", 'w', encoding='utf-8') as f:
        for i in range(79000000500, 79000001500):
            f.write(f"{i}|Пользователь_{i}\n")
    
    print("Созданы тестовые файлы: тест_файл_1.txt, тест_файл_2.txt")
    
    # Тестируем на созданных файлах
    process_files("тест_файл_1.txt", "тест_файл_2.txt", "тест_результаты")