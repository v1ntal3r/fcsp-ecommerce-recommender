"""Timing of the sorting algorithms and matplotlib plots.

Owner: Vincent. Measures dataset size (100 to 20,000 products) and
expression complexity (simple vs complex), compared with Big-O.
"""

import csv
import random
import time
import statistics
from types import SimpleNamespace

REPEATS = 3
DATA_PATH = "data/products.csv"
SEED = 25112026 #simply the date we started working on this (to keep results repreducable)


def load_benchmark_items(n): 
    items = []
    with open(DATA_PATH, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f): 
            item = SimpleNamespace(
                price = float(row["price"]),
                rating = float(row["rating"]), 
                discount = float(row["discount"]), 
                review_count = int(row["review_count"]), 
                is_bestseller = row["is_bestseller"] == "True"
            )
            items.append(item)
    n = min(len(items), n)
    return random.Random(SEED).sample(items, n)
        
        
def time_sort(algorithm, items, key, expression=None, repeats=REPEATS):
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        algorithm.sort(items, key, expression)
        finish = time.perf_counter()
        times.append(finish - start)
    return statistics.median(times)
    
def run_benchmarks():
    raise NotImplementedError("run_benchmarks (Vincent)")