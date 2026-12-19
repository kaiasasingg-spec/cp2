from django.shortcuts import render
from products.models import get_all

SHOP_NAME = 'TechShop'


def home(request):
    context = {
        'shop_name': SHOP_NAME,
        'products_count': len(get_all()),
    }
    return render(request, 'pages/home.html', context)


def about(request):
    context = {
        'shop_name': SHOP_NAME,
        'email': 'info@techshop.example',
        'phone': '+380 44 123 45 67',
        'schedule': ['Пн-Пт: 9:00-18:00', 'Сб: 10:00-15:00', 'Нд: вихідний'],
    }
    return render(request, 'pages/about.html', context)
