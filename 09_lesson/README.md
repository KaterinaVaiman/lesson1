# Домашняя работа 9 — SQLAlchemy

В папке находятся три независимых pytest-теста для сущности `Student`:

- добавление записи в базу данных;
- изменение существующей записи;
- удаление записи.

Все операции выполняются через SQLAlchemy ORM. Каждый тест создаёт уникальные
данные и удаляет их через SQLAlchemy в блоке `finally`, поэтому повторные
запуски и запуск тестов в другом порядке не требуют изменения кода.

Тесты используют отдельную таблицу `skypro_lesson9_students` и не изменяют
учебные таблицы `student`, `subject`, `users`, `teacher` и `group_student`.
Таблица для тестов создаётся перед прогоном и удаляется после него.

## Настройка подключения

Установите зависимости из корня репозитория:

```bash
python -m pip install -r 09_lesson/requirements.txt
```

Для запуска с локальной PostgreSQL задайте строку подключения в переменной
окружения `DATABASE_URL`. Логин и пароль нельзя добавлять в код или коммитить
в Git.

PowerShell:

```powershell
$env:DATABASE_URL="postgresql+psycopg2://USER:PASSWORD@localhost:5432/DATABASE"
```

macOS/Linux:

```bash
export DATABASE_URL="postgresql+psycopg2://USER:PASSWORD@localhost:5432/DATABASE"
```

Замените `USER`, `PASSWORD` и `DATABASE` своими данными PostgreSQL. Если порт
отличается от стандартного, замените также `5432`.

## Запуск

Все тесты:

```bash
pytest 09_lesson
```

Проверка стиля:

```bash
flake8 09_lesson
```

Если `DATABASE_URL` не задана, тесты автоматически используют изолированную
базу SQLite в памяти. Поэтому команда `pytest 09_lesson` сразу запускает все
три теста. При заданной переменной те же тесты выполняются в PostgreSQL через
драйвер `psycopg2-binary`.
