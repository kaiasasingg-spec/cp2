from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('available/', views.product_available, name='available'),
    path('catalog/', views.catalog, name='catalog'),
    path('<int:product_id>/', views.product_detail, name='detail'),
]
