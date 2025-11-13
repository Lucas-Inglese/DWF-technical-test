import requests

BASE_END_POINT = "https://fapi.binance.com" # found here https://developers.binance.com/docs/derivatives/usds-margined-futures/general-info
ENDPOINT = "/fapi/v1/aggTrades" # given in the statement


def fetch_agg_trades(symbol="BTCUSDT", limit=500):
    """ Fetch aggregate trades from the Binance API for a specific (USD-M Futures) symbol"""
    url = BASE_END_POINT + ENDPOINT
    params = {
        "symbol": symbol,
        "limit": limit
    }

    response = requests.get(url, params=params, timeout=5)
    response.raise_for_status()

    return response.json()