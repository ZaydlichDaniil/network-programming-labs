# ЛР3: REST API каталогу товарів спортивного магазину (Flask)
#   Ендпоінти:  /items        GET, POST
#               /items/<id>   GET, PUT, DELETE
#   HTTP Basic аутентифікація - користувачі у файлі accounts.txt   (рівень Medium)
#   Каталог зберігається у файлі products.json                  (рівень Medium)
#   Обмін даними - JSON

import json
from functools import wraps
from pathlib import Path

from flask import Flask, jsonify, request

BASE_DIR = Path(__file__).parent
ACCOUNTS_PATH = BASE_DIR / "accounts.txt"
CATALOG_PATH = BASE_DIR / "products.json"

# поля, які має кожен товар (крім id)
FIELDS = ("title", "price", "size", "weight")

app = Flask(__name__)


# ---------- робота з файлами ----------

def read_accounts():
    """accounts.txt: кожен рядок має вигляд  логін:пароль"""
    accounts = {}
    if not ACCOUNTS_PATH.exists():
        ACCOUNTS_PATH.write_text("admin:qwerty\nmanager:shop2026\n", encoding="utf-8")
    for line in ACCOUNTS_PATH.read_text(encoding="utf-8").splitlines():
        if ":" in line:
            login, password = line.strip().split(":", 1)
            accounts[login] = password
    return accounts


def load_products():
    if not CATALOG_PATH.exists():
        start_data = [
            {"id": 1, "title": "Running shoes", "price": 2899, "size": "42", "weight": 0.6},
            {"id": 2, "title": "Yoga mat", "price": 650, "size": "183x61", "weight": 1.2},
            {"id": 3, "title": "Dumbbell", "price": 499, "size": "5kg", "weight": 5.0},
        ]
        save_products(start_data)
    with open(CATALOG_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def save_products(products):
    with open(CATALOG_PATH, "w", encoding="utf-8") as fh:
        json.dump(products, fh, indent=2, ensure_ascii=False)


def find_product(products, product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


# ---------- аутентифікація ----------

def auth_required(view):
    """Декоратор: пускає до ендпоінту тільки з правильним логіном/паролем."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        creds = request.authorization
        accounts = read_accounts()
        if creds is None or accounts.get(creds.username) != creds.password:
            return (jsonify(error="authentication required"), 401,
                    {"WWW-Authenticate": 'Basic realm="shop"'})
        return view(*args, **kwargs)
    return wrapper


def bad_request(text):
    return jsonify(error=text), 400


def check_fields(body, partial=False):
    """Перевіряє тіло запиту. partial=True - для PUT, де можна передати не всі поля."""
    if not isinstance(body, dict):
        return "body must be a JSON object"
    if not partial:
        missing = [field for field in FIELDS if field not in body]
        if missing:
            return f"missing fields: {', '.join(missing)}"
    for field in ("price", "weight"):
        if field in body and (not isinstance(body[field], (int, float)) or body[field] < 0):
            return f"'{field}' must be a non-negative number"
    return None


# ---------- /items ----------

@app.route("/items", methods=["GET"])
@auth_required
def all_products():
    return jsonify(load_products())


@app.route("/items", methods=["POST"])
@auth_required
def add_product():
    body = request.get_json(silent=True)
    error = check_fields(body)
    if error:
        return bad_request(error)

    products = load_products()
    next_id = max((p["id"] for p in products), default=0) + 1
    product = {"id": next_id}
    product.update({field: body[field] for field in FIELDS})

    products.append(product)
    save_products(products)
    return jsonify(product), 201


# ---------- /items/<id> ----------

@app.route("/items/<int:product_id>", methods=["GET"])
@auth_required
def show_product(product_id):
    product = find_product(load_products(), product_id)
    if product is None:
        return jsonify(error=f"item {product_id} not found"), 404
    return jsonify(product)


@app.route("/items/<int:product_id>", methods=["PUT"])
@auth_required
def edit_product(product_id):
    body = request.get_json(silent=True)
    error = check_fields(body, partial=True)
    if error:
        return bad_request(error)

    products = load_products()
    product = find_product(products, product_id)
    if product is None:
        return jsonify(error=f"item {product_id} not found"), 404

    for field in FIELDS:
        if field in body:
            product[field] = body[field]
    save_products(products)
    return jsonify(product)


@app.route("/items/<int:product_id>", methods=["DELETE"])
@auth_required
def remove_product(product_id):
    products = load_products()
    product = find_product(products, product_id)
    if product is None:
        return jsonify(error=f"item {product_id} not found"), 404

    products.remove(product)
    save_products(products)
    return jsonify(deleted=product)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
