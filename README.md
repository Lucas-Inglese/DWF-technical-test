# DWF Technical Test

This repository contains the solutions for the two parts of the assignment.

## Project Structure
```
|- part_1_hash_table/
|    |- hash_table.py
|    |- tests_hash_table.py
|    |- main.py
|    |- gutenberg.txt
|
|- part_2_binance/
|    |- api.py
|    |- parser.py
|    |- main.py
|    |- benchmark_output.txt
```

---

## Part 1. Hash Table

We need to implement a fixed size hash table supporting `insert`, `get`, `remove`, `get_first`, and `get_last` in O(1) average time, while preserving insertion and update order.

### Design Overview

The structure uses a fixed-size array with linear probing, plus a doubly linked list where each entry stores a direct pointer to its node, which keeps updates and ordering operations constant time. In the main script, the table size is set to `2 * number_of_words` to keep the load factor low.

### Linear Probing with Deletions

When probing, `None` means the slot was never used and stops the search, whereas `deleted` marks a previously used slot and probing must continue. I store the first deleted slot encountered and keep scanning until the key or an unused slot appears, then select the appropriate insertion position.

### Complexity

All operations (`insert`, `get`, `remove`, `get_first`, `get_last`) run in O(1) average time thanks to the low load factor and constant-time linked list operations.

### Tests

The test script checks inserts, updates, probing, removals, and reinsertion after deletions to ensure correct lookup behavior and ordering.

---

## Part 2. Binance Aggregate Trades

### API Connection

I used the Binance USD-M Futures documentation to locate the endpoint:

- Base URL: `https://fapi.binance.com`
- Endpoint: `/fapi/v1/aggTrades`

The function `fetch_agg_trades` performs a simple GET request with `requests`, validates the response, and returns the raw list of aggregate trades.

### Parsing

Each trade returned by the API is a dictionary containing several fields.  
The parser extracts the required keys:

- `a` (aggregate trade id)  
- `p` (price)  
- `q` (quantity)  
- `f` / `l` (first and last trade ids)  
- `T` (timestamp)  
- `m` (buyer-is-maker flag)

The parsing function runs in constant time per trade since it only performs field accesses.  
A helper function prints a few parsed entries in JSON format to match the structure shown in the statement.

### Benchmark

The API returns at most 1000 trades, so I repeat the parsed list to build a larger synthetic dataset.  
This allows testing the parser on several million entries and measuring how the execution time scales with the input size.  
The benchmark goes from 10 percent to 100 percent of the dataset and writes the results to `benchmark_output.txt`.

### Complexity

Parsing is linear in the number of trades (O(n)).  
Each individual parse operation is constant time, and the benchmark shows that the average time per trade remains stable as the input grows.

