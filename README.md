# StoreDVD - Интернет-магазин DVD

Веб-приложение на Django для продажи DVD-дисков с фильмами. Проект включает в себя полноценный REST API, документацию Swagger и контейнеризацию с Docker.

## Содержание

- [Особенности проекта](#особенности-проекта)
- [Технологический стек](#технологический-стек)
- [Требования](#требования)
- [Быстрый старт с Docker](#быстрый-старт-с-docker)
- [Локальная разработка](#локальная-разработка)
- [API Документация](#api-документация)
- [Структура проекта](#структура-проекта)
- [Использование](#использование)
- [Устранение неполадок](#устранение-неполадок)

## Особенности проекта

- **Каталог товаров** - разделы, карточки товаров, детальная информация
- **Поиск** - по названию, режиссёру, актёрам, описанию
- **REST API** - полноценный API для всех операций
- **Swagger/ReDoc** - интерактивная документация API
- **Docker** - готовая контейнеризация для быстрого развёртывания
- **PostgreSQL/SQLite** - поддержка обеих СУБД
- **CORS** - настроенный Cross-Origin Resource Sharing
- **Адаптивный дизайн** - работает на всех устройствах

## Технологический стек

- **Backend**: Django 5.1.2, Django REST Framework
- **База данных**: PostgreSQL 15 / SQLite3
- **API Документация**: drf-yasg (Swagger/OpenAPI)
- **Контейнеризация**: Docker, docker-compose
- **Production сервер**: Gunicorn
- **Веб-сервер**: Nginx (опционально)
- **CORS**: django-cors-headers

## Требования

### Вариант 1: Запуск с Docker (рекомендуется)
- Docker Desktop 20.10+
- docker-compose 1.29+

### Вариант 2: Локальная разработка
- Python 3.11+
- PostgreSQL 15+ (опционально, можно использовать SQLite)
- pip

## Быстрый старт с Docker

### Шаг 1: Клонирование и подготовка

```powershell
# Перейдите в директорию проекта
cd q:\WORK\PYT\storedvd\storedvd\storedvd

# Создайте файл .env на основе примера
Copy-Item .env.example .env
```

### Шаг 2: Запуск проекта

```powershell
# Сборка и запуск всех контейнеров
docker-compose up --build

# Или в фоновом режиме
docker-compose up -d --build
```

### Шаг 3: Инициализация базы данных

После первого запуска выполните миграции и создайте суперпользователя:

```powershell
# Применить миграции
docker-compose exec web python manage.py migrate

# Создать суперпользователя для админ-панели
docker-compose exec web python manage.py createsuperuser

# Загрузить тестовые данные (опционально)
docker-compose exec web python manage.py loaddata fixtures/initial_data.json
```

### Шаг 4: Доступ к приложению

После запуска приложение доступно по следующим адресам:

| Сервис | URL | Описание |
|--------|-----|----------|
| **Главная страница** | http://localhost:8000 | Основной сайт магазина |
| **Админ-панель** | http://localhost:8000/admin/ | Панель администратора Django |
| **API Root** | http://localhost:8000/api/ | Корневой endpoint REST API |
| **Swagger UI** | http://localhost:8000/swagger/ | Интерактивная документация API |
| **ReDoc** | http://localhost:8000/redoc/ | Альтернативная документация API |

### Управление контейнерами

```powershell
# Остановить контейнеры
docker-compose stop

# Запустить остановленные контейнеры
docker-compose start

# Перезапустить контейнеры
docker-compose restart

# Остановить и удалить контейнеры
docker-compose down

# Остановить и удалить контейнеры вместе с volumes (БД будет удалена!)
docker-compose down -v
```

## Локальная разработка (без Docker)

# Просмотр логов
docker-compose logs -f web

# Зайти в контейнер
docker-compose exec web bash
```

## Локальная разработка (без Docker)

### Шаг 1: Создание виртуального окружения

```powershell
# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
.\venv\Scripts\Activate.ps1

# Для обычного cmd:
# venv\Scripts\activate.bat
```

### Шаг 2: Установка зависимостей

```powershell
# Обновление pip
python -m pip install --upgrade pip

# Установка всех зависимостей
pip install -r requirements.txt
```

### Шаг 3: Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Для SQLite (по умолчанию)
DATABASE_ENGINE=django.db.backends.sqlite3
DATABASE_NAME=db.sqlite3

# Для PostgreSQL (альтернатива)
# DATABASE_ENGINE=django.db.backends.postgresql
# DATABASE_NAME=storedvd
# DATABASE_USER=storedvd_user
# DATABASE_PASSWORD=storedvd_pass
# DATABASE_HOST=localhost
# DATABASE_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3030
```

### Шаг 4: Инициализация базы данных

```powershell
# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Собрать статические файлы
python manage.py collectstatic --noinput
```

### Шаг 5: Запуск сервера разработки

```powershell
# Запуск Django development server
python manage.py runserver

# Приложение будет доступно по адресу http://127.0.0.1:8000
```

## API Документация

### Swagger UI

Swagger предоставляет интерактивную документацию с возможностью тестирования API прямо из браузера:

**URL**: http://localhost:8000/swagger/

**Возможности:**
- Просмотр всех доступных endpoints
- Тестирование запросов прямо из интерфейса
- Просмотр моделей данных
- Экспорт схемы в JSON/YAML

### ReDoc

Альтернативная документация в формате ReDoc с удобной навигацией:

**URL**: http://localhost:8000/redoc/

### Основные API endpoints

#### Разделы каталога

```http
GET /api/sections/ - Список всех разделов
GET /api/sections/{id}/ - Детальная информация о разделе
GET /api/sections/{id}/products/ - Товары в разделе
```

#### Товары

```http
GET /api/products/ - Список всех товаров
GET /api/products/{id}/ - Детальная информация о товаре

# Фильтрация
GET /api/products/?section=1 - Товары определённого раздела
GET /api/products/?year=2020 - Товары по году
GET /api/products/?country=USA - Товары по стране

# Поиск
GET /api/products/?search=matrix - Поиск по названию, режиссёру, актёрам

# Сортировка
GET /api/products/?ordering=-price - Сортировка по убыванию цены
GET /api/products/?ordering=year - Сортировка по году
```

### Примеры запросов

#### cURL

```bash
# Получить список всех товаров
curl -X GET "http://localhost:8000/api/products/" -H "accept: application/json"

# Поиск товаров
curl -X GET "http://localhost:8000/api/products/?search=matrix" -H "accept: application/json"

# Получить товар по ID
curl -X GET "http://localhost:8000/api/products/1/" -H "accept: application/json"
```

#### Python

```python
import requests

# Получить список товаров
response = requests.get('http://localhost:8000/api/products/')
products = response.json()

# Поиск
response = requests.get('http://localhost:8000/api/products/', params={'search': 'matrix'})
results = response.json()

# Получить детали товара
response = requests.get('http://localhost:8000/api/products/1/')
product = response.json()
```

#### JavaScript (Fetch API)

```javascript
// Получить список товаров
fetch('http://localhost:8000/api/products/')
  .then(response => response.json())
  .then(data => console.log(data));

// Поиск
fetch('http://localhost:8000/api/products/?search=matrix')
  .then(response => response.json())
  .then(data => console.log(data));
```

## Структура проекта

```
storedvd/
├── storedvd/                   # Основное приложение Django
│   ├── settings.py            # Настройки проекта
│   ├── urls.py                # Главные URL маршруты
│   ├── wsgi.py                # WSGI конфигурация
│   └── asgi.py                # ASGI конфигурация
│
├── shop/                       # Приложение магазина
│   ├── models.py              # Модели данных
│   ├── views.py               # Представления (шаблонные)
│   ├── api_views.py           # API представления
│   ├── serializers.py         # DRF сериализаторы
│   ├── urls.py                # URL маршруты приложения
│   ├── api_urls.py            # API маршруты
│   ├── forms.py               # Формы
│   ├── admin.py               # Настройки админ-панели
│   ├── context_processors.py  # Контекстные процессоры
│   ├── static/                # Статические файлы
│   │   ├── styles/
│   │   ├── js/
│   │   └── images/
│   ├── templates/             # HTML шаблоны
│   └── migrations/            # Миграции базы данных
│
├── media/                      # Загруженные файлы (изображения товаров)
├── staticfiles/                # Собранные статические файлы (production)
│
├── Dockerfile                  # Конфигурация Docker образа
├── docker-compose.yml          # Оркестрация контейнеров
├── nginx.conf                  # Конфигурация Nginx
├── requirements.txt            # Python зависимости
├── .env.example                # Пример переменных окружения
├── .dockerignore               # Исключения для Docker
├── .gitignore                  # Исключения для Git
├── manage.py                   # Django management скрипт
└── README.md                   # Документация проекта
```

## Использование

### Добавление товаров

1. Войдите в админ-панель: http://localhost:8000/admin/
2. Перейдите в раздел "Товары"
3. Нажмите "Добавить товар"
4. Заполните все поля и сохраните

### Работа с API

Вы можете использовать API для интеграции с внешними приложениями:

```python
# Пример интеграции с фронтенд-приложением
import requests

API_BASE_URL = 'http://localhost:8000/api'

def get_all_products():
    """Получить все товары"""
    response = requests.get(f'{API_BASE_URL}/products/')
    return response.json()

def search_products(query):
    """Поиск товаров"""
    response = requests.get(f'{API_BASE_URL}/products/', params={'search': query})
    return response.json()

def get_product_details(product_id):
    """Детали товара"""
    response = requests.get(f'{API_BASE_URL}/products/{product_id}/')
    return response.json()
```

### Настройка CORS для фронтенд-приложения

Если вы разрабатываете отдельный фронтенд, убедитесь что добавили его URL в переменную окружения:

```env
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:3030,http://yourdomain.com
```

## Устранение неполадок

### Проблема: Контейнеры не запускаются

```powershell
# Проверьте логи
docker-compose logs

# Пересоберите контейнеры
docker-compose down
docker-compose up --build
```

### Проблема: База данных не инициализирована

```powershell
# Выполните миграции вручную
docker-compose exec web python manage.py migrate
```

### Проблема: Статические файлы не загружаются

```powershell
# Соберите статические файлы
docker-compose exec web python manage.py collectstatic --noinput
```

### Проблема: Ошибка "no changes detected" при миграциях

Это предупреждение, а не ошибка. Оно означает, что модели не изменились с момента последней миграции.

### Проблема: PostgreSQL не удается подключиться

Убедитесь, что:
1. Контейнер БД запущен: `docker-compose ps`
2. Проверьте переменные окружения в `.env`
3. Дождитесь полной инициализации PostgreSQL (может занять 10-20 секунд)

```powershell
# Проверить статус контейнера БД
docker-compose ps db

# Посмотреть логи БД
docker-compose logs db
```

## Переменные окружения
```

### Проблема: Порт 8000 уже занят

Измените порт в `docker-compose.yml`:

```yaml
services:
  web:
    ports:
      - "8080:8000"  # Измените 8000 на свободный порт
```

## Переменные окружения

| Переменная | Описание | Значение по умолчанию |
|-----------|----------|----------------------|
| `DEBUG` | Режим отладки | `True` |
| `SECRET_KEY` | Секретный ключ Django | (генерируется автоматически) |
| `ALLOWED_HOSTS` | Разрешенные хосты | `localhost,127.0.0.1` |
| `DATABASE_ENGINE` | Движок БД | `django.db.backends.sqlite3` |
| `DATABASE_NAME` | Имя БД | `db.sqlite3` |
| `DATABASE_USER` | Пользователь БД | - |
| `DATABASE_PASSWORD` | Пароль БД | - |
| `DATABASE_HOST` | Хост БД | `localhost` |
| `DATABASE_PORT` | Порт БД | `5432` |
| `CORS_ALLOWED_ORIGINS` | Разрешенные origins для CORS | `http://localhost:3030` |

## Модели данных

## Модели данных

### Section (Раздел)
- `title` - Название раздела

### Product (Товар)
- `title` - Название
- `section` - Раздел (FK)
- `image` - Изображение
- `price` - Цена
- `year` - Год выпуска
- `country` - Страна
- `director` - Режиссёр
- `play` - Продолжительность (минуты)
- `cast` - Актёры
- `description` - Описание
- `data` - Дата добавления

### Order (Заказ)
- `need_delivery` - Необходимость доставки
- `discount` - Скидка (FK)
- `name` - Имя покупателя
- `phone` - Телефон
- `email` - Email
- `address` - Адрес доставки
- `notice` - Примечания
- `date_order` - Дата заказа
- `data_send` - Дата отправки
- `status` - Статус заказа

## Лицензия

MIT License



## Поддержка

При возникновении вопросов:
1. Проверьте раздел [Устранение неполадок](#устранение-неполадок)
2. Изучите документацию Swagger: http://localhost:8000/swagger/
3. Проверьте логи: `docker-compose logs -f`

---

**Успешного развёртывания!**
