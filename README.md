# Task Manager API

REST API для управления задачами, построенный на FastAPI, SQLAlchemy и PostgreSQL.
Поддерживает фильтрацию, поиск, пагинацию и миграции базы данных через Alembic. 
Полностью контейнеризован с Docker.

## Стек

- **FastAPI** – веб-фреймворк
- **SQLAlchemy 2.0** – ORM
- **Pydantic v2** – валидация данных
- **PostgreSQL** – база данных
- **Alembic** – миграции
- **Docker / Docker Compose** – контейнеризация

## Требования

- Docker и Docker Compose
- Либо локально:
  - Python 3.12+
  - PostgreSQL 16+
  - pip

## Быстрый старт (Docker)

### 1. Клонируйте репозиторий

```bash
git clone https://github.com/YaroslavVol/python-test-app.git
cd python-test-app
```

### 2. Настройте переменные окружения

Создайте файл .env в корне проекта по примеру .env.example:

```bash
cp .env.example .env
```

Если PostgeSql запущен локально, смените порт в .env

### 3. Запустите сервисы

```bash
docker-compose up -d --build
```

### 4. Примените миграции

```bash
docker-compose exec api alembic upgrade head
```

После этого API будет доступен по адресу http://localhost:8000

Swagger-документация: http://localhost:8000/docs