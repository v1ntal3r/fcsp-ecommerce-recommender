"""Explore the raw Kaggle data before cleaning it.

Owner: Vincent. Run from the repo root:  python3 src/data/explore_dataset.py

Findings saved on my pc in a obsidian file
"""

import pandas as pd

PRODUCTS_PATH = "data/raw/amazon_products.csv"
CATEGORIES_PATH = "data/raw/amazon_categories.csv"
N_ROWS = 50_000 # we later decided to use 20 especially due to sorting algorythms, with 2^15 meaning 15 splits for merge sort to be able to use


def first_look(products, categories):
    """Step 1: size and first rows of both tables."""
    print(products.shape)
    print(products.head())
    print(categories.shape)
    print(categories.head())


def info_and_describe(products):
    """dtypes, missing values and statistics."""
    products.info()
    print(products[["price", "listPrice", "stars", "reviews"]].describe())
    # Findings (first 50k rows):
    # min of price, listPrice, stars, reviews is 0 meaning missing
    # reviews: 25 % 50 % and 75 % are all 0 but mean is ~92 mostly broken
    # price: mean 62 vs median 38, right-skewed, max 2953.76 is an outlier effecting the data


def count_zero_prices(products):
    """Learning how to use a mask."""
    counter_zero = 0
    counter_non_zero = 0
    for price in products["price"]:
        if price == 0:
            counter_zero += 1
        else:
            counter_non_zero += 1
    print("loop -> zero:", counter_zero, "non-zero:", counter_non_zero)

    price_zero = products["price"] == 0
    print(price_zero.value_counts())
    # Output (first 50k rows): zero 2079, non-zero 47921


def find_valid_products(products):
    """Step 5: keep only products with price > 0 and stars > 0."""
    matches = 0
    for row in products.itertuples():
        if row.price > 0 and row.stars > 0:
            matches += 1
    print("loop:", matches)

    valid_mask = (products["price"] > 0) & (products["stars"] > 0)
    print("pandas:", valid_mask.sum())

    valid = products[valid_mask]
    print(valid.shape)
    return valid


def best_sellers(valid):
    """Step 5, task 2: how many valid products are best sellers."""
    n_best = valid["isBestSeller"].sum()
    print("best sellers:", n_best)

    pct_best = n_best / len(valid) * 100
    print(f"share: {pct_best:.2f} %")

    bestsellers = valid[valid["isBestSeller"]]
    print(bestsellers.shape)


def main():
    products = pd.read_csv(PRODUCTS_PATH, nrows=N_ROWS)
    categories = pd.read_csv(CATEGORIES_PATH)

    # Comment steps in or out (Cmd + /) to see only what you're working on
    # first_look(products, categories)
    # info_and_describe(products)
    # count_zero_prices(products)
    valid = find_valid_products(products)
    best_sellers(valid)

if __name__ == "__main__":
    main()