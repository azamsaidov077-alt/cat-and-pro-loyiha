from django.contrib import admin
from django.urls import path
from app1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('category/', views.category, name='category_list'),
    path('category/<int:pk>/', views.category, name='category_detail'),
]
