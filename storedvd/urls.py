"""
URL configuration for storedvd project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import RedirectView
from django.conf import settings
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Настройка Swagger/OpenAPI документации
schema_view = get_schema_view(
    openapi.Info(
        title="StoreDVD API",
        default_version='v1',
        description="""
        # API интернет-магазина DVD
        
        Это API для управления интернет-магазином DVD-дисков.
        
        ## Основные возможности:
        - Просмотр разделов каталога
        - Получение списка товаров
        - Детальная информация о товаре
        - Поиск по товарам
        - Управление заказами
        
        ## Технологии:
        - Django 5.1.2
        - Django REST Framework
        - PostgreSQL / SQLite
        - Docker & docker-compose
        """,
        terms_of_service="https://www.storedvd.ru/terms/",
        contact=openapi.Contact(email="contact@storedvd.ru"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('shop/', include('shop.urls')),
    path('', RedirectView.as_view(url='/shop/', permanent=True)),
    
    # Swagger документация
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', 
            schema_view.without_ui(cache_timeout=0), 
            name='schema-json'),
    path('swagger/', 
         schema_view.with_ui('swagger', cache_timeout=0), 
         name='schema-swagger-ui'),
    path('redoc/', 
         schema_view.with_ui('redoc', cache_timeout=0), 
         name='schema-redoc'),
    
    # API endpoints (если будут добавлены)
    path('api/', include('shop.api_urls')),
]

# Обработчик ошибки 404
handler404 = 'shop.views.handler404'

# Статические и медиа файлы (только для разработки)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
