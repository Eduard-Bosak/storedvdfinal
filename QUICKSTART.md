# Быстрый старт StoreDVD

Краткое руководство по запуску проекта StoreDVD с использованием Docker.

## Требования

- Docker Desktop 20.10+
- docker-compose 1.29+

## Запуск за 3 шага

### 1. Подготовка

```powershell
# Создать файл с настройками
Copy-Item .env.example .env
```

### 2. Запуск

```powershell
# Запустить все контейнеры
docker-compose up --build
```

Подождите 1-2 минуты, пока запустятся PostgreSQL и Django.

### 3. Создание администратора

Откройте новое окно PowerShell в той же папке:

```powershell
# Создать суперпользователя
docker-compose exec web python manage.py createsuperuser
```

Введите:
- Имя пользователя (например: admin)
- Email
- Пароль (дважды)

## Готово!

Откройте в браузере:

- **Главная страница**: http://localhost:8000
- **Swagger API**: http://localhost:8000/swagger/
- **ReDoc API**: http://localhost:8000/redoc/
- **Админ-панель**: http://localhost:8000/admin/

## Основные команды

```powershell
# Остановить контейнеры
docker-compose stop

# Запустить заново
docker-compose start

# Посмотреть логи
docker-compose logs -f web

# Полностью удалить (включая БД)
docker-compose down -v
```

## Локальная разработка (без Docker)

Если нужно работать без Docker:

```powershell
# Создать виртуальное окружение
python -m venv venv
.\venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt

# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Запустить сервер
python manage.py runserver
```


