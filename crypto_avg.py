import requests

def get_weekly_data(symbol, limit=100):
    """
    Fetches weekly k-line data for a given symbol from Binance API.
    Returns a list of closing prices (floats).
    """
    urls = [
        "https://api.binance.com/api/v3/klines",
        "https://api.binance.us/api/v3/klines"
    ]

    params = {
        "symbol": symbol,
        "interval": "1w",
        "limit": limit
    }

    for url in urls:
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()

            # Format of kline:
            # [
            #   Open time,
            #   Open,
            #   High,
            #   Low,
            #   Close, (Index 4)
            #   ...
            # ]

            closing_prices = [float(candle[4]) for candle in data]
            return closing_prices

        except requests.exceptions.RequestException:
            continue

    print(f"Error fetching data for {symbol} from all sources.")
    return []

def calculate_average(prices):
    if not prices:
        return 0.0
    return sum(prices) / len(prices)

def main():
    print("Fetching weekly data for BTC and ETH...")

    # Fetch data
    btc_prices = get_weekly_data("BTCUSDT")
    eth_prices = get_weekly_data("ETHUSDT")

    if not btc_prices or not eth_prices:
        print("Failed to retrieve data for one or both assets.")
        return

    # Calculate averages
    btc_avg = calculate_average(btc_prices)
    eth_avg = calculate_average(eth_prices)

    # Calculate the average of the two assets
    combined_avg = (btc_avg + eth_avg) / 2

    print("-" * 30)
    print(f"Data points (weeks): {len(btc_prices)}")
    print(f"BTC Weekly Average Price: ${btc_avg:,.2f}")
    print(f"ETH Weekly Average Price: ${eth_avg:,.2f}")
    print("-" * 30)
    print(f"Combined Average Value: ${combined_avg:,.2f}")
    print("-" * 30)

if __name__ == "__main__":
    main()
