from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse

def index(request):
    return HttpResponse("""
    <h1>🎉 Каталог товаров готов!</h1>
    <p><a href="/catalog/" class="btn">📦 Список товаров</a></p>  <!-- ← ГЛАВНАЯ! -->
    <p><a href="/catalog/products/new/">➕ Создать товар</a></p>
    <p><a href="/admin/">⚙️ Админка</a></p>
    <style>
        body{font-family:Arial;padding:50px;background:#f0f8ff;text-align:center;}
        .btn {display:inline-block;background:#007bff;color:white;padding:15px 30px;text-decoration:none;border-radius:8px;font-size:18px;margin:10px;}
        .btn:hover {background:#0056b3;}
    </style>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('catalog/', include('catalog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
