# Перевірка сервера з ЛР2 без Postman: шлемо запити з різними заголовками
# Спочатку запустити web_server.py, потім цей файл.

import requests

BASE = "http://127.0.0.1:8000"

checks = [
    ("GET /", "/", None),
    ("currency, без заголовка", "/currency?today&key=value", None),
    ("currency, JSON", "/currency?today&key=value", "application/json"),
    ("currency, XML", "/currency?code=EUR", "application/xml"),
    ("невідома валюта", "/currency?code=GBP", None),
]

for title, path, ctype in checks:
    headers = {"Content-Type": ctype} if ctype else {}
    r = requests.get(BASE + path, headers=headers)
    print(f"=== {title}  [{r.status_code}, {r.headers.get('Content-Type')}]")
    print(r.text.strip(), "\n")
