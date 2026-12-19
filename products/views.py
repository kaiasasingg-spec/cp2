from django.http import Http404
from django.shortcuts import render
from .models import get_all, get_available, get_by_id

SORT_OPTIONS = {
    'name': ('name', False),
    'price': ('price', False),
    '-price': ('price', True),
    'quantity': ('quantity', True),
}


def apply_sort(products, sort):
    if sort in SORT_OPTIONS:
        field, reverse = SORT_OPTIONS[sort]
        return sorted(products, key=lambda p: p[field], reverse=reverse)
    return list(products)


def product_list(request):
    sort = request.GET.get('sort', '')
    context = {
        'title': 'Каталог усіх товарів',
        'products': apply_sort(get_all(), sort),
        'sort': sort,
    }
    return render(request, 'products/catalog.html', context)


def product_available(request):
    sort = request.GET.get('sort', '')
    context = {
        'title': 'Товари в наявності',
        'products': apply_sort(get_available(), sort),
        'sort': sort,
    }
    return render(request, 'products/catalog.html', context)


def product_detail(request, product_id):
    product = get_by_id(product_id)
    if product is None:
        raise Http404('Товар не знайдено')
    return render(request, 'products/product_detail.html', {'product': product})
