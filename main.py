import requests
import time
import os
from telegram import Bot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
THRESHOLD = float(os.environ.get("THRESHOLD", "1.0"))

bot = Bot(token=BOT_TOKEN)

def get_price_bybit():
    try:
        data = requests.get("https://api.bybit.com/v2/public/tickers?symbol=BTCUSDT").json()
        return float(data["result"][0]["last_price"])
    except:
        return None

def get_price_huobi():
    try:
        data = requests.get("https://api.huobi.pro/market/detail/merged?symbol=btcusdt").json()
        return float(data["tick"]["close"])
    except:
        return None

def check_spread():
    bybit = get_price_bybit()
    huobi = get_price_huobi()
    if bybit is None or huobi is None:
        return
    spread = abs(huobi - bybit) / ((huobi + bybit) / 2) * 100
    print(f"Bybit: {bybit}, Huobi: {huobi}, Spread: {spread:.2f}%")
    if spread >= THRESHOLD:
        bot.send_message(chat_id=CHAT_ID, text=f"🚨 Арбитраж!
Bybit: {bybit}
Huobi: {huobi}
Spread: {spread:.2f}%")

if __name__ == "__main__":
    while True:
        check_spread()
        time.sleep(60)
