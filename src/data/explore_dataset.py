"""Explore the raw Kaggle data before cleaning it.

Owner: Vincent. Run from the repo root:  python3 src/data/explore_dataset.py

Findings saved on my pc in a obsidian file
"""

import pandas as pd

PRODUCTS_PATH = "data/raw/amazon_products.csv"
CATEGORIES_PATH = "data/raw/amazon_categories.csv"
# How many rows to READ (testing only): 50_000 = fast, None = full 1.4M file.
# Not the final sample size clean_dataset.py later keeps ~20_000 products
# (log2(20_000) 14.3, MergeSort splits ~15 levels deep making it a lot easier to sort 20000 files for the ui 
N_ROWS = None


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
    """keep only products with price > 0 and stars > 0."""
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
    """how many valid products are best sellers."""
    n_best = valid["isBestSeller"].sum()
    print("best sellers:", n_best)

    pct_best = n_best / len(valid) * 100
    print(f"share: {pct_best:.2f} %")

    bestsellers = valid[valid["isBestSeller"]]
    print(bestsellers.shape)


def merge_categories(valid, categories):
    """add category_name to every valid product."""
    merged = valid.merge(categories, left_on="category_id", right_on="id")
    print(merged.shape)
    print(merged[["title", "price", "category_id", "category_name"]].head())
    return merged


# Limit the 248 categories down to 10 and ~20_000 products
def pick_categories(merged):
    # find 30 most popular categories within the valid sample
    counts = merged["category_name"].value_counts()
    print(counts.head(30))

    #group by category name, only take the price column into account, find the median in this case
    median_price = merged.groupby("category_name")["price"].median()
    
    #find the mean of bestsellers through the 1 and 0, for the bestsellers to find the percentage
    best_share = merged.groupby("category_name")["isBestSeller"].mean() * 100

#make a table where all of these data sets are connected 
    overview = pd.DataFrame({
        "products": counts,
        "median_price": median_price,
        "best_%": best_share,
    })

    # only categories with enough products, biggest first
    overview = overview[overview["products"] >= 2000]
    for column in ["median_price", "best_%", "products"]:
        print(f"\n=== sorted by {column} ===")
        print(overview.sort_values(column, ascending=False).head(30))
    return overview


def main():
    products = pd.read_csv(PRODUCTS_PATH, nrows=N_ROWS)
    categories = pd.read_csv(CATEGORIES_PATH)

    # first_look(products, categories)
    # info_and_describe(products)
    # count_zero_prices(products)
    valid = find_valid_products(products)
    # best_sellers(valid)
    merged = merge_categories(valid, categories)   
    pick_categories(merged)

if __name__ == "__main__":
    main()