"""Timing of the sorting algorithms and matplotlib plots.

Owner: Vincent. Measures dataset size (100 to 20,000 products) and
expression complexity (simple vs complex), compared with Big-O.
"""

import csv
import random
import time
import statistics
from types import SimpleNamespace
import matplotlib.pyplot as plt

REPEATS = 3
DATA_PATH = "data/products.csv"
SEED = 25112026 #simply the date we started working on this (to keep results repreducable)
SIZES = [100, 500, 1000, 2000, 5000, 10000, 20000]
INSERTION_LIMIT = 5000
SORT_KEY = "price"
from src.sorting.insertion_sort import InsertionSort
from src.sorting.merge_sort import MergeSort
from src.sorting.quick_sort import QuickSort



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
    
    
def benchmark_sizes(sizes=SIZES):
    algorithms = [InsertionSort(), MergeSort(), QuickSort()]
    results = {}
    for algorithm in algorithms:
        results[algorithm.name] = []
    for n in sizes:
        items = load_benchmark_items(n)
        for algorithm in algorithms:
            if algorithm.name == "InsertionSort" and n > INSERTION_LIMIT:
                continue
            seconds = time_sort(algorithm, items, SORT_KEY)
            results[algorithm.name].append((n, seconds))
            print(f"{n:>6} {algorithm.name:<14} {seconds:.4f} s")
    return results


def plot_sizes(results):
    fig, ax = plt.subplots(figsize=(8, 5))
    for name, pairs in results.items():
        ns = [n for n, seconds in pairs]
        times = [seconds for t, seconds in pairs]
        ax.plot(ns, times, marker="o", label=name)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Number of products (n)")
    ax.set_ylabel("Time (s)")
    ax.set_title("Sorting time vs. input size")
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    return fig

def run_benchmarks():
    raise NotImplementedError("run_benchmarks (Vincent)")