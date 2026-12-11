# ЛР2. Веб-сервер на Flask

| Пункт | Що зроблено |
|---|---|
| 1 | Flask-сервер на `127.0.0.1:8000` |
| 2 | `GET /` → `Hello World!` |
| 3 | `GET /currency?today&key=value` → `USD - 41,5` (параметри читаються через `request.args.get`) |
| 4 | Той самий `/currency` дивиться на заголовок `Content-Type`: `application/json` → JSON, `application/xml` → XML, інакше текст |

## Запуск
```
pip install flask requests
python web_server.py
python check_server.py      # у другому терміналі
```

## Postman (п.4)
GET `http://127.0.0.1:8000/currency?today&key=value` → вкладка **Headers** → додати
`Content-Type: application/json` (або `application/xml`) → Send.
Без цього заголовка прийде звичайний текст.
