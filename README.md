# AircraftMonitoring

## Описание проекта

AircraftMonitoring — учебный Python-проект для получения, обработки и хранения информации о воздушных судах.

Проект использует внешние API для получения географических данных стран и информации о воздушных судах, после чего сохраняет полученные данные в базе данных PostgreSQL.

## Основные возможности

- Получение координат и географических границ стран через Nominatim API.
- Получение информации о воздушных судах через OpenSky Network API.
- Сохранение данных в PostgreSQL.
- Обновление существующих записей без создания дубликатов.
- Подсчёт количества воздушных судов по странам.
- Получение полного списка воздушных судов.
- Расчёт средней скорости.
- Поиск воздушных судов со скоростью выше средней.
- Поиск воздушных судов по ключевому слову в позывном.

## Используемые технологии

- Python 3.12
- PostgreSQL 16
- Requests
- Psycopg2
- Python-dotenv
- Pytest
- Black
- isort
- Flake8
- Mypy
- Poetry

## Структура проекта

```text
AircraftMonitoring/
├── src/
│   ├── api/
│   │   ├── nominatim.py
│   │   └── opensky.py
│   ├── database/
│   │   ├── db_creator.py
│   │   └── db_manager.py
│   ├── utils/
│   │   └── config.py
│   └── main.py
├── tests/
│   └── test_db_manager.py
├── .env.example
├── .gitignore
├── .flake8
├── README.md
├── pyproject.toml
└── poetry.lock
```

## Установка и настройка

### 1. Клонирование проекта

```bash
git clone https://github.com/SolokhnenkoTaisia/AircraftMonitoring.git
cd AircraftMonitoring
```

### 2. Установка зависимостей

```bash
poetry install
```

### 3. Настройка переменных окружения

Создайте файл `.env` в корневой папке проекта на основе `.env.example`.

Укажите параметры подключения к PostgreSQL:

```env
DB_NAME=aircraft_monitoring
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 4. Создание базы данных

Создайте базу данных `aircraft_monitoring` в PostgreSQL.

Таблицы создаются программой автоматически при запуске.

### 5. Запуск проекта

```bash
poetry run python -m src.main
```

Программа получает данные из внешних API и сохраняет их в PostgreSQL.

## Работа с базой данных

Для выполнения запросов используется класс `DBManager`.

Он предоставляет следующие методы:

| Метод | Назначение |
|---|---|
| `get_countries_and_aeroplanes_count()` | Количество воздушных судов по странам |
| `get_all_aeroplanes()` | Получение всех воздушных судов |
| `get_avg_speed()` | Расчёт средней скорости |
| `get_aeroplanes_with_higher_speed()` | Поиск воздушных судов быстрее средней скорости |
| `get_aeroplanes_with_keyword(keyword)` | Поиск по ключевому слову |

## Тестирование

Для запуска автоматических тестов:

```bash
poetry run python -m pytest
```

## Проверка качества кода

```bash
poetry run black --check src tests
poetry run isort --check-only src tests
poetry run flake8 src tests
poetry run mypy src
```

## Источники данных

- [Nominatim OpenStreetMap](https://nominatim.org/)
- [OpenSky Network](https://opensky-network.org/)

## Автор

Учебный проект AircraftMonitoring.

GitHub: [SolokhnenkoTaisia](https://github.com/SolokhnenkoTaisia)
