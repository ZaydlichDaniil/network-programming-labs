# ЛР1. Робота з HTTP протоколом, запитами та публічними API

| Пункт | Що зроблено | Файл |
|---|---|---|
| 1 | Запит курсу в Postman | див. нижче |
| 2 | Курс USD та EUR за попередній тиждень через `requests` | `nbu_rates.py` |
| 3 | Графік зміни курсів (`matplotlib`) | `nbu_rates.py` → `rates_chart.png` |
| 4 | Telegram через `telethon`: учасники чату, відправка повідомлення | `tg_client.py` |

## п.1 — Postman
New → HTTP Request → метод **GET**, адреса (дати підставити свої, формат РРРРММДД):

```
https://bank.gov.ua/NBU_Exchange/exchange_site?start=20261116&end=20261122&valcode=usd&sort=exchangedate&order=asc&json
```

Send → у вкладці Body буде JSON-масив, по одному об'єкту на кожен день (`exchangedate`, `cc`, `rate`).
Без параметра `json` НБУ віддає XML.

## Запуск
```
pip install requests matplotlib telethon
python nbu_rates.py
python tg_client.py
```
