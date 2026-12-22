from math import isfinite

from django.http import Http404, HttpResponseBadRequest
from django.shortcuts import redirect, render

from .models import get_all, get_available, get_by_id

SORT_FIELDS = ('name', 'price', 'quantity')


def _parse_price(params, key):
    raw = params.get(key, '').strip()
    if not raw:
        return None
    try:
        value = float(raw)
    except ValueError:
        raise ValueError(f'Параметр {key} має бути числом')
    if not isfinite(value):
        raise ValueError(f'Параметр {key} має бути числом')
    if value < 0:
        raise ValueError(f'Параметр {key} не може бути від\'ємним')
    return value


def _render_products(request, products, title):
    sort = request.GET.get('sort', '')
    search = request.GET.get('search', '').strip()
    try:
        min_price = _parse_price(request.GET, 'min_price')
        max_price = _parse_price(request.GET, 'max_price')
        if min_price is not None and max_price is not None and min_price > max_price:
            raise ValueError('min_price не може бути більшим за max_price')
        if sort and sort.removeprefix('-') not in SORT_FIELDS:
            raise ValueError('Невідоме поле сортування')
    except ValueError as error:
        return HttpResponseBadRequest(str(error), content_type='text/plain; charset=utf-8')

    needle = search.casefold()
    products = [
        p for p in products
        if needle in p['name'].casefold()
        and (min_price is None or p['price'] >= min_price)
        and (max_price is None or p['price'] <= max_price)
    ]

    if sort:
        field = sort.removeprefix('-')
        products.sort(
            key=lambda p: p[field].casefold() if field == 'name' else p[field],
            reverse=sort.startswith('-'),
        )

    context = {'title': title, 'products': products, 'sort': sort}
    return render(request, 'products/catalog.html', context)


def product_list(request):
    return _render_products(request, get_all(), 'Каталог усіх товарів')


def product_available(request):
    return _render_products(request, get_available(), 'Товари в наявності')


def catalog(request):
    return redirect('products:list')


def product_detail(request, product_id):
    product = get_by_id(product_id)
    if product is None:
        raise Http404('Товар не знайдено')
    return render(request, 'products/product_detail.html', {'product': product})
