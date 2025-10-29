# Многоступенчатая сборка Docker-образа для Django приложения

# Этап 1: Базовый образ Python
FROM python:3.11-slim as base

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Установка рабочей директории
WORKDIR /app

# Копирование файла зависимостей
COPY requirements.txt .

# Установка Python-зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Этап 2: Production образ
FROM python:3.11-slim

# Установка PostgreSQL клиента
RUN apt-get update && apt-get install -y \
    libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Создание пользователя для запуска приложения (безопасность)
RUN useradd -m -u 1000 django && \
    mkdir -p /app/staticfiles /app/media && \
    chown -R django:django /app

WORKDIR /app

# Копирование установленных зависимостей из базового образа
COPY --from=base /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=base /usr/local/bin /usr/local/bin

# Копирование кода приложения
COPY --chown=django:django . .

# Переключение на непривилегированного пользователя
USER django

# Открытие порта
EXPOSE 8000

# Скрипт запуска (будет создан отдельно)
CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && gunicorn storedvd.wsgi:application --bind 0.0.0.0:8000 --workers 3"]
