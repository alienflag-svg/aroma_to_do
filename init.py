#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Создаёт БД (если нет) и нужные таблицы. Путь к БД берёт из cfg.py."""

import os
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

try:
    import config
except ImportError:
    sys.exit('Ошибка: рядом нет config.py. Сначала выполните инициализацию.')

DB_PATH = os.path.join(BASE_DIR, config.db_path)
SQL_PATH = os.path.join(BASE_DIR, 'init.sql')




def main():
    if not os.path.exists(SQL_PATH):
            sys.exit(f'Ошибка: не найден SQL-файл: {SQL_PATH}')

    with open(SQL_PATH, 'r', encoding='utf-8') as f:
        sql = f.read()

    if not sql.strip():
        sys.exit(f'Ошибка: файл {SQL_PATH} пуст.')

    db_exists = os.path.exists(DB_PATH)
    print(f'БД: {DB_PATH} ({"существует" if db_exists else "будет создана"})')

    conn = sqlite3.connect(DB_PATH)

    try:
        # транзакция: всё или ничего
        with conn:
            conn.executescript(sql)
    except sqlite3.Error as e:
        # откат уже произошёл (with conn), БД не тронута
        sys.exit(f'Ошибка при выполнении {SQL_PATH}: {e}')
    except Exception as e:
        sys.exit(f'Неожиданная ошибка: {e}')
    finally:
        conn.close()

    print('Готово: таблицы созданы/проверены.')


if __name__ == '__main__':
    main()