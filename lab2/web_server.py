# ЛР2, пп. 1-4: простий веб-сервер на Flask (порт 8000)
#   п.1 - запуск сервера на порту 8000
#   п.2 - GET /            -> "Hello World!"
#   п.3 - GET /currency    -> статичний курс, параметри беремо з URL
#   п.4 - формат відповіді залежить від заголовка Content-Type (json / xml / текст)

import xml.etree.ElementTree as ET

from flask import Flask, Response, jsonify, request

app = Flask(__name__)

# "курс" поки що статичний, як вимагає п.3
STATIC_RATES = {"USD": 41.5, "EUR": 48.2}


def build_xml(payload, root_name="response"):
    """Перетворює простий словник у XML-рядок."""
    root = ET.Element(root_name)
    for tag, value in payload.items():
        ET.SubElement(root, tag).text = str(value)
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


def answer(payload, as_text):
    """Обирає формат відповіді за заголовком Content-Type запиту (п.4)."""
    content_type = request.headers.get("Content-Type", "")

    if content_type.startswith("application/json"):
        return jsonify(payload)
    if content_type.startswith("application/xml"):
        return Response(build_xml(payload), mimetype="application/xml")
    # заголовка немає (або інший) - звичайний текст
    return Response(as_text, mimetype="text/plain")


@app.get("/")
def index():
    return "Hello World!"


@app.get("/currency")
def currency():
    # приклад: /currency?today&extra=value  або  /currency?code=EUR
    code = request.args.get("code", "USD").upper()
    extra = request.args.get("key")
    is_today = "today" in request.args   # параметр без значення, перевіряємо наявність

    if code not in STATIC_RATES:
        return Response(f"Unknown currency: {code}", status=404, mimetype="text/plain")

    current_rate = STATIC_RATES[code]
    payload = {"currency": code, "rate": current_rate, "today": is_today}
    if extra is not None:
        payload["key"] = extra

    text = f"{code} - {str(current_rate).replace('.', ',')}"
    return answer(payload, text)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
