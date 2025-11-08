from django.urls import path, re_path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.cartdetail, name='cartdetail'),
    path('/add/<int:productid>/', views.addtocart, name='addtocart'),
    path('remove/<int:productid>/', views.delfromcart, name='delfromcart'),
    path('/sub/<int:productid>/', views.subfromcart, name='subfromcart'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)