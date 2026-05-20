# Электронное учебное пособие

Веб-приложение для изучения учебных материалов и прохождения тестов.

## Возможности

- Просмотр контента по разделам и темам
- Поиск по материалам
- Прохождение тестов (одиночный выбор, множественный выбор, текстовый ввод)
- Сохранение прогресса обучения
- Закладки для быстрого доступа к темам
- Панель администратора для управления контентом

## Технологии

- Flask (Python)
- SQLite
- Bootstrap 5

## Запуск

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Загрузка демо-контента

```bash
python demo_content/load_demo.py
```

### 3. Запуск приложения

```bash
python run.py
```

Приложение откроется по адресу: http://localhost:5000

## Вход для администратора

- **Логин:** admin
- **Пароль:** admin123

## Структура проекта

```
elearning/
├── app/
│   ├── __init__.py       # Flask app factory
│   ├── models.py         # SQLAlchemy models
│   ├── routes/           # Route handlers
│   │   ├── auth.py       # Authentication
│   │   ├── content.py     # Content browsing
│   │   ├── test.py       # Testing
│   │   ├── admin.py      # Admin panel
│   │   └── api.py        # API endpoints
│   ├── templates/        # HTML templates
│   └── static/           # CSS, JS
├── instance/             # SQLite database
├── demo_content/         # Demo data loader
├── config.py             # Configuration
├── run.py                # Entry point
└── requirements.txt      # Dependencies
```

## Сборка в .exe (для локальной демонстрации)

```bash
pip install pyinstaller
python build_exe.py
```

## Деплой на сервер (GitHub Actions)

Настройте секреты в репозитории:
- `SECRET_KEY` — секретный ключ Flask
- `SSH_KEY` — приватный SSH ключ
- `SERVER_HOST` — адрес сервера
- `SERVER_USER` — имя пользователя

При пуше в main автоматически выполняется деплой.