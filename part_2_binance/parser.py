import time
import statistics


def parse_trade(raw):
    """ Extract the required fields from a raw aggregate trade entry"""
    return {
        "a": raw["a"],
        "p": raw["p"],
        "q": raw["q"],
        "f": raw["f"],
        "l": raw["l"],
        "T": raw["T"],
        "m": raw["m"]
    }


def parse_all_trades(trades):
    """ Parse a list of raw aggregate trade entries """
    return [parse_trade(t) for t in trades]


def benchmark_parsing_full(trades, output_path="benchmark_output.txt"):
    """ Benchmark parsing performance from 10 percent to 100 percent of the dataset into a .txt file """

    if not trades:
        raise ValueError("Input trade list is empty.")

    percentages = [i / 100 for i in range(10, 101, 10)]
    avg_times = []

    with open(output_path, "w") as file:

        file.write("Benchmark scaling from 10% to 100% of the data\n")
        file.write("------------------------------------------------\n")
        file.write("Percent    Trades    Total Time (s)      Avg per trade (s)\n\n")

        for pct in percentages:
            n = int(len(trades) * pct)
            subset = trades[:n]

            start = time.perf_counter()
            for t in subset:
                parse_trade(t)
            end = time.perf_counter()

            total = end - start
            avg = total / n
            avg_times.append(avg)

            file.write(f"{int(pct*100):<10}{n:<10}{total:<18.6f}{avg:<18.9f}\n")

        mean_avg = statistics.mean(avg_times)
        std_avg = statistics.stdev(avg_times) if len(avg_times) > 1 else 0.0

        file.write("\nSummary\n")
        file.write("-------\n")
        file.write(f"Mean avg time per trade: {mean_avg:.9f} seconds\n")
        file.write(f"Std  avg time per trade: {std_avg:.9f} seconds\n")

    return output_path
