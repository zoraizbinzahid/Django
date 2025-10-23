from django.urls import path
from . import views

urlpatterns = [
    path('', views.zoraiz, name='zoraiz'),
    path('<int:coffee_id>/', views.coffee_detail, name='coffee_detail'),
    path('coffee_stores/', views.coffee_store_view, name='coffee_stores'),
]
