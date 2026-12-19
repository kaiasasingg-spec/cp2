PRODUCTS = [
    {'id': 1, 'name': 'Ноутбук Lenovo IdeaPad', 'price': 24999, 'category': 'Ноутбуки', 'quantity': 12, 'description': 'Ноутбук з екраном 15.6 дюйма, 16 ГБ оперативної пам\'яті та накопичувачем SSD на 512 ГБ для роботи і навчання.'},
    {'id': 2, 'name': 'Смартфон Samsung Galaxy A54', 'price': 15499, 'category': 'Смартфони', 'quantity': 4, 'description': 'Смартфон з екраном 6.4 дюйма та основною камерою на 50 МП.'},
    {'id': 3, 'name': 'Навушники Sony WH-1000XM4', 'price': 9999, 'category': 'Аудіо', 'quantity': 0, 'description': 'Бездротові навушники з активним шумозаглушенням і автономністю до 30 годин.'},
    {'id': 4, 'name': 'Миша Logitech MX Master 3', 'price': 3299.5, 'category': 'Аксесуари', 'quantity': 25, 'description': 'Ергономічна бездротова миша для роботи з великою кількістю вікон і документів.'},
    {'id': 5, 'name': 'Клавіатура Keychron K2', 'price': 3799, 'category': 'Аксесуари', 'quantity': 5, 'description': 'Механічна бездротова клавіатура компактної розкладки.'},
    {'id': 6, 'name': 'Монітор Dell U2723QE', 'price': 21999, 'category': 'Монітори', 'quantity': 0, 'description': 'Монітор 27 дюймів з роздільною здатністю 4K, матрицею IPS і портом USB-C.'},
    {'id': 7, 'name': 'Планшет Apple iPad 10', 'price': 17999, 'category': 'Планшети', 'quantity': 8, 'description': 'Планшет з екраном 10.9 дюйма та пам\'яттю 64 ГБ.'},
    {'id': 8, 'name': 'Веб-камера Logitech C920', 'price': 2499, 'category': 'Аксесуари', 'quantity': 1, 'description': 'Веб-камера Full HD з вбудованим мікрофоном для відеозв\'язку.'},
]


def get_all():
    return PRODUCTS


def get_available():
    return [p for p in PRODUCTS if p['quantity'] > 0]


def get_by_id(product_id):
    return next((p for p in PRODUCTS if p['id'] == product_id), None)
