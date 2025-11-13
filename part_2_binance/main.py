from api import fetch_agg_trades
from parser import parse_all_trades, benchmark_parsing_full
import json


def pretty_print(trades):
    """ Print trades in a readable JSON format. """
    print(json.dumps(trades, indent=2))


if __name__ == "__main__":
    # Fetch aggregate trades from Binance
    raw = fetch_agg_trades(limit=500)

    # Parse the information
    parsed = parse_all_trades(raw)

    # Print some example in json to better visualize the dictionaries
    pretty_print(parsed[:5])

    # Expand dataset artificially to perform a reliable benchmark (we use parsed to focus only on the parsing)
    large_dataset = parsed * 10_000

    # Verify the complexity of the computation (result in the benchmark_output.txt file)
    benchmark_parsing_full(large_dataset)