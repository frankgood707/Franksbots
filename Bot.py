import requests

def get_btc_price():
    r = requests.get("https://api.coinbase.com/v2/prices/BTC-USD/spot")
    return float(r.json()["data"]["amount"])

def run_bot():
    btc = get_btc_price()
    print("BTC price:", btc)

    if btc > 70000:
        print("Market may move up")
    else:
        print("No trade")

run_bot()
