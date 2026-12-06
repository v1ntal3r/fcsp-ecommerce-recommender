"""Turn the raw Kaggle files into data/products.csv.

Owner: Vincent. Run once:  python3 -m src.data.clean_dataset

Input (not in Git, too big): data/raw/amazon_products.csv and
data/raw/amazon_categories.csv from Kaggle

about 20,000 rows, write data/products.csv.
keep 10 categories decided, sample 20000, 2000 per category
drop price 0 and undrated products
join cat names
compute discount
"""
import pandas as pd
import numpy as np

PRODUCTS_PATH = "data/raw/amazon_products.csv"
CATEGORIES_PATH = "data/raw/amazon_categories.csv"
OUTPUT_PATH = "data/products.csv"
CATEGORIES = ["Computers & Tablets", "Men's Shoes", "Kids' Furniture", "Camera & Photo", "Video Games", 
              "Women's Clothing", "Toys & Games", "Sports & Fitness", "Kitchen & Dining", "Craft Supplies & Materials"]
USD_TO_EUR = 1/1.0813 # Deutsche Bundesbank exchangerate average of 2023 from ECV reference (same year as data set)
SEED = 25112026 #simply the date we started working on this (to keep results repreducable)
PER_CATEGORY = 2000


def load_valid(products, categories):
    """Keep products with price, stars > 0 and add category_name"""
    valid_mask = (products["price"] > 0) & (products["stars"] > 0)
    valid = products[valid_mask]
    merged = valid.merge(categories, left_on="category_id", right_on="id")
    return merged
    
    
def keep_categories(df):
    """Keep only the rows whose category_name is in CATEGORIES, predetermined through src/data/explore_dataset.py"""
    mask = df["category_name"].isin(CATEGORIES)
    return df[mask]
    
    
def match_columns(df):
    """Rename columns to the Product attribute names and keep only those 8 we agreed on, other two will be added later"""
    df = df.rename(columns={"stars": "rating", 
                            "asin": "product_id",
                            "title": "name",
                            "reviews": "review_count",
                            "isBestSeller":"is_bestseller",
                            "category_name": "category",
                            "listPrice": "list_price"
                            })
    df = df[["product_id", "name", "category", "price",
         "list_price", "rating", "review_count", "is_bestseller"]]
    return df


def convert_prices(df):
    """check where list prices are not greater than price, assign current price to list, apply discounts and conversions"""
    df = df.copy()
    mask = df["price"] >= df["list_price"] # check if list price is not greater than price
    df.loc[mask, "list_price"] = df["price"] # assign current price to list price
    df["discount"] = ((df["list_price"] - df["price"]) / df["list_price"] * 100).round(1)   #discount
    df["price"] = (df["price"] * USD_TO_EUR).round(2) #conversion
    df["list_price"] = (df["list_price"] * USD_TO_EUR).round(2) #conversion
    return df


def add_stock(df):
    """random number generator with our SEED, give random stock value between 0 and 100 to each item"""
    df = df.copy()
    rng = np.random.default_rng(SEED)
    df["stock"] = rng.integers(0, 101, size=len(df))
    return df
    

def Per_cat_2000(df):
    pass

def write_product_csv(df, path):
    pass
    

def main():
    products = pd.read_csv(PRODUCTS_PATH)
    categories = pd.read_csv(CATEGORIES_PATH)
    merged = load_valid(products, categories)
    kept = keep_categories(merged)
    matched = match_columns(kept)
    converted = convert_prices(matched)
    stock = add_stock(converted)
    


if __name__ == "__main__":
    main()


