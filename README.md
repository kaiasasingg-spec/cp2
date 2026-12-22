# Django catalog

## Запуск

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

## Query Parameters

Працюють для `/products/` та `/products/available/`.

| Параметр | Значення |
|---|---|
| `sort` | `name`, `price`, `quantity`; з `-` у зворотному порядку |
| `search` | частина назви, без урахування регістру |
| `min_price`, `max_price` | невід'ємні числа |

## Приклади

- `/products/?sort=name`
- `/products/?sort=-price`
- `/products/?sort=quantity`
- `/products/?search=mouse`
- `/products/?search=logitech`
- `/products/?min_price=100&max_price=5000`
- `/products/?min_price=50&sort=-price`
- `/products/?search=Logitech&sort=price`
- `/products/available/?max_price=5000&sort=-quantity`
- `/products/catalog/` перенаправляє на `/products/`

## Помилки

- `400`: `/products/?sort=color`
- `400`: `/products/?min_price=abc`
- `400`: `/products/?min_price=500&max_price=100`
- `400`: `/products/?max_price=-1`
- `404`: `/products/999/`
