# ЛР1, пп. 2-3: курс валют НБУ за попередній тиждень (requests) + графік (matplotlib)
# Використовую точку входу НБУ, яка одразу віддає курс за ПЕРІОД (start..end),
# тому для кожної валюти потрібен лише один запит.

import datetime as dt

import matplotlib.pyplot as plt
import requests

API_URL = "https://bank.gov.ua/NBU_Exchange/exchange_site"
CURRENCIES = ["USD", "EUR"]


def previous_week():
    """Повертає понеділок і неділю попереднього календарного тижня."""
    today = dt.date.today()
    this_monday = today - dt.timedelta(days=today.weekday())
    start = this_monday - dt.timedelta(days=7)
    end = this_monday - dt.timedelta(days=1)
    return start, end


def load_rates(valcode, start, end):
    """Запит до API НБУ. Повертає список пар (дата, курс)."""
    request_url = (f"{API_URL}?start={start:%Y%m%d}&end={end:%Y%m%d}"
           f"&valcode={valcode.lower()}&sort=exchangedate&order=asc&json")
    resp = requests.get(request_url, timeout=10)
    resp.raise_for_status()

    result = []
    for row in resp.json():
        # НБУ віддає дату рядком у форматі 17.11.2026
        day = dt.datetime.strptime(row["exchangedate"], "%d.%m.%Y").date()
        result.append((day, row["rate"]))
    return result


def print_table(title, rows):
    print(f"\n{title}")
    print("-" * 22)
    for day, value_uah in rows:
        print(f"{day:%d.%m.%Y}   {value_uah:>9.4f}")


def draw_chart(all_rates, start, end):
    """Малює лінію для кожної валюти на одному графіку і зберігає його у png."""
    fig, ax = plt.subplots(figsize=(9, 5))

    for code, rows in all_rates.items():
        x_dates = [d for d, _ in rows]
        values = [r for _, r in rows]
        ax.plot(x_dates, values, marker="s", label=code)

    ax.set_title(f"NBU exchange rate, {start:%d.%m} - {end:%d.%m.%Y}")
    ax.set_xlabel("Date")
    ax.set_ylabel("UAH")
    ax.legend()
    ax.grid(alpha=0.4)
    fig.autofmt_xdate()          # нахиляє підписи дат, щоб не налазили
    fig.tight_layout()
    fig.savefig("rates_chart.png", dpi=120)
    print("\nГрафік збережено у rates_chart.png")
    plt.show()


def main():
    start, end = previous_week()
    print(f"Період: {start:%d.%m.%Y} - {end:%d.%m.%Y}")

    all_rates = {}
    for code in CURRENCIES:
        try:
            rows = load_rates(code, start, end)
        except requests.RequestException as err:
            print(f"Не вдалося отримати {code}: {err}")
            continue
        all_rates[code] = rows
        print_table(code, rows)

    if all_rates:
        draw_chart(all_rates, start, end)


if __name__ == "__main__":
    main()
