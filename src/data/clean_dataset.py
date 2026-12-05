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

PRODUCTS_PATH = "data/raw/amazon_products.csv"
CATEGORIES_PATH = "data/raw/amazon_categories.csv"
OUTPUT_PATH = "data/products.csv"
CATEGORIES = ["Computers & Tablets", "Men's Shoes", "Kids' Furniture", "Camera & Photo", "Video Games", 
              "Women's Clothing", "Toys & Games", "Sports & Fitness", "Kitchen & Dining", "Craft Supplies & Materials"]
USD_TO_EUR = 0.92356090 #price at 5.12.2026 12:43 from xe.com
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
    """Rename columns to the Product attribute names and keep only those 8, other two will be added later"""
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
    pass
    
def add_stick(df):
    pass
    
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


if __name__ == "__main__":
    main()


