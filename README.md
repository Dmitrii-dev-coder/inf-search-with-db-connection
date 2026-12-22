# Информационная система: данные о самолётах

Приложение для получения данных о самолётах, находящихся сейчас в воздухе, с помощью открытого API и загрузки полученных данных в базу данных PostgreSQL.

## Описание

Программа получает данные о географических координатах стран и самолётах в их воздушных пространствах через публичные API, сохраняет их в базу данных и предоставляет пользователю консольный интерфейс для просмотра информации.

## Требования

- Python 3.14+
- PostgreSQL 14+
- Poetry (управление зависимостями)

## Установка

1. Установить зависимости:

```powershell
poetry install
```

2. Настроить подключение к БД — создать файл `.env`:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aircraft_db
DB_USER=postgres
DB_PASSWORD=ваш_пароль
```

3. Создать базу данных в PostgreSQL:

```sql
CREATE DATABASE aircraft_db
    WITH ENCODING 'UTF8'
    LC_COLLATE = 'en_US.UTF-8'
    LC_CTYPE = 'en_US.UTF-8';
```

## Запуск

```powershell
cmd /c "set PGCLIENTENCODING=UTF8 && poetry run python main.py"
```

## Использование

После запуска программа:
1. Создаёт таблицы в БД (если не существуют)
2. Получает данные о странах через Nominatim API
3. Получает данные о самолётах через OpenSky API
4. Заполняет таблицы данными
5. Запускает интерактивное меню

### Меню программы

| Пункт | Описание |
|-------|----------|
| 1 | Список стран и количество самолётов |
| 2 | Список всех самолётов |
| 3 | Средняя скорость самолётов |
| 4 | Самолёты со скоростью выше средней |
| 5 | Поиск самолётов по ключевому слову в позывном |
| 0 | Выход |

### Поиск по ключевому слову

Позывной состоит из кода авиакомпании и номера рейса (например `BAW142`). Введите код авиакомпании:
- `BAW` — British Airways
- `RYR` — Ryanair
- `ACA` — Air Canada
- `AAL` — American Airlines

## Структура проекта

```
Inf_search_with_db_connection/
├── main.py                    # Точка входа
├── pyproject.toml             # Зависимости и настройки
├── poetry.lock                # Фиксированные версии
├── .env                       # Параметры подключения к БД
├── .env_sample                # Шаблон .env
├── .gitignore
├── README.md                  # Документация
├── src/
│   ├── __init__.py
│   ├── api.py                 # Запросы к Nominatim и OpenSky API
│   ├── config.py              # Конфигурация приложения
│   ├── db_manager.py          # Класс DBManager для работы с БД
│   ├── user_interface.py      # Консольный интерфейс с меню
│   ├── utils.py               # Вспомогательные функции
│   └── migration/
│       ├── __init__.py        # Создание таблиц и заполнение данными
│       ├── create_table_1.sql # SQL: создание таблицы countries
│       └── create_table_2.sql # SQL: создание таблицы aeroplanes
└── tests/
    ├── __init__.py
    ├── test_api.py            # Тесты для API
    ├── test_config.py         # Тесты для конфигурации
    └── test_utils.py          # Тесты для утилит
```

## Используемые технологии

- **Python 3.14** — язык программирования
- **psycopg** — драйвер для PostgreSQL
- **requests** — HTTP-клиент для работы с API
- **rich** — красивый вывод в консоли
- **Poetry** — управление зависимостями
- **pytest** — фреймворк для тестирования
- **flake8 / isort / mypy** — линтеры и проверка типов

## API

- **OpenSky Network** — https://opensky-network.org/
- **Nominatim (OpenStreetMap)** — https://nominatim.openstreetmap.org/

## Авторы

Goldyrev Dmitrii — Python-разработчик (курс Python-разработчик)
