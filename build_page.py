"""Build index.html: one page, six stocks, every fall of 50 % or more.

Reads <TICKER>_daily.csv and <TICKER>_falls.json from the data folder given as
the first argument and writes index.html next to this script, with all data
embedded so the page works without a server.

    python build_page.py /path/to/data_folder
"""
import csv
import json
import os
import sys
from datetime import date

TICKERS = ["NVDA", "MSFT", "GOOGL", "AAPL", "META", "AMZN"]
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = sys.argv[1]
EPOCH = date(1970, 1, 1)


def day_number(iso):
    return (date.fromisoformat(iso) - EPOCH).days


stocks = []
for t in TICKERS:
    days, closes = [], []
    with open(os.path.join(DATA, t + "_daily.csv")) as f:
        for row in csv.DictReader(f):
            days.append(day_number(row["date"]))
            closes.append(float("%.5g" % float(row["close"])))
    info = json.load(open(os.path.join(DATA, t + "_falls.json"), encoding="utf-8"))
    # days are stored as differences to keep the page small
    steps = [days[0]] + [b - a for a, b in zip(days, days[1:])]
    stocks.append({"ticker": t, "name": info["name"], "first_day": info["first_day"],
                   "last_close_day": info["last_close_day"], "steps": steps, "close": closes,
                   "falls": info["falls"], "current": info["current"]})

template = open(os.path.join(HERE, "page_template.html"), encoding="utf-8").read()
data = json.dumps(stocks, ensure_ascii=False, separators=(",", ":"))
page = template.replace("/*DATA*/null", data)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("index.html written, %d KB" % (len(page.encode()) // 1024))
