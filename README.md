# VK Bot Template

Учебный шаблон VK-бота на **vkbottle** с примерами всех основных возможностей фреймворка.

## Стек

- **vkbottle** — фреймворк для создания VK-ботов
- **SQLAlchemy** (async) — ORM
- **aiosqlite** — асинхронный драйвер SQLite
- **Alembic** — миграции БД
- **Pydantic** — валидация данных и схемы
- **uv** — менеджер зависимостей

## Структура проекта

```
├── main.py                        # Точка входа
├── app/
│   ├── config.py                  # Конфигурация (pydantic-settings)
│   ├── logger.py                  # Настройка логирования
│   ├── database/
│   │   ├── database.py            # Engine, Base, session maker
│   │   └── db_manager.py          # Контекстный менеджер для работы с БД
│   ├── models/
│   │   ├── user.py                # Модель User
│   │   └── note.py                # Модель Note
│   ├── schemas/
│   │   ├── users.py               # Pydantic-схемы пользователей
│   │   └── notes.py               # Pydantic-схемы заметок
│   ├── repositories/
│   │   ├── base.py                # Базовый репозиторий (CRUD)
│   │   ├── users.py               # Репозиторий пользователей
│   │   └── notes.py               # Репозиторий заметок
│   └── managers/
│       ├── users_manager.py       # Бизнес-логика пользователей
│       └── notes_manager.py       # Бизнес-логика заметок
├── bot/
│   ├── bot.py                     # Инициализация бота
│   ├── states.py                  # FSM-состояния (BaseStateGroup)
│   ├── rules.py                   # Кастомные правила (ABCRule)
│   ├── keyboards.py               # Клавиатуры (обычные и inline)
│   ├── error_handler.py           # Обработчик ошибок (ErrorHandler)
│   ├── handlers/
│   │   ├── basic.py               # Базовые хендлеры (привет, меню, помощь)
│   │   ├── notes.py               # CRUD заметок + FSM
│   │   └── examples.py            # Примеры: regex, вложения, VK API
│   └── middlewares/
│       ├── registration.py        # Авто-регистрация пользователей
│       └── logging.py             # Логирование входящих сообщений
└── alembic/                       # Миграции БД
```

## Архитектурные паттерны

- **Repository** — абстракция над БД, все CRUD-операции в `BaseRepository`
- **Manager** — бизнес-логика поверх репозиториев
- **DBManager** — контекстный менеджер, объединяющий репозитории и менеджеры в одну сессию

## Примеры VK API / vkbottle

| Возможность | Файл | Описание |
|---|---|---|
| Текстовые хендлеры | `handlers/basic.py` | Обработка по тексту (`text=`) |
| Regex-правила | `handlers/examples.py` | Обработка по регулярному выражению (`regex=`) |
| Вложения | `handlers/examples.py` | Обработка фото (`AttachmentTypeRule`) |
| Callback-кнопки | `handlers/notes.py` | Inline-клавиатура с `Callback` + `raw_event` |
| Обычная клавиатура | `keyboards.py` | `Keyboard` с `Text`-кнопками |
| FSM (стейт-машина) | `handlers/notes.py`, `states.py` | Пошаговый диалог через `BaseStateGroup` |
| Мидлвари | `middlewares/` | `pre`/`post` обработка (`BaseMiddleware`) |
| Кастомные правила | `rules.py` | `ABCRule` — `AdminRule`, `MinLengthRule` |
| Обработка ошибок | `error_handler.py` | `ErrorHandler` с регистрацией обработчиков |
| Прямой вызов VK API | `handlers/examples.py` | `bot.api.users.get()` — получение профиля |
| Payload-кнопки | `handlers/examples.py` | Обработка `payload` из обычной клавиатуры |

## Быстрый старт

```bash
# 1. Клонировать репозиторий
git clone <repo-url>
cd individual-project-template-bot

# 2. Установить зависимости
uv sync

# 3. Настроить окружение
cp .env.example .env
# Вписать BOT_TOKEN в .env

# 4. Применить миграции
uv run python -m alembic upgrade head

# 5. Запустить бота
uv run python main.py
```

## Как масштабировать под свою тему

1. Добавить новую модель в `app/models/`
2. Создать схемы в `app/schemas/`
3. Создать репозиторий в `app/repositories/` (наследовать `BaseRepository`)
4. Создать менеджер в `app/managers/`
5. Зарегистрировать в `app/database/db_manager.py`
6. Создать хендлеры в `bot/handlers/`
7. Подключить хендлеры в `bot/bot.py`
8. Сгенерировать миграцию: `uv run python -m alembic revision --autogenerate -m "описание"`
9. Применить: `uv run python -m alembic upgrade head`

## Тестирование

```bash
uv run python -m pytest tests/ -v
```
