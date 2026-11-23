"""Turn the raw Kaggle files into data/products.csv.

Owner: Vincent. Run once:  python3 -m src.data.clean_dataset

Input (not in Git, too big): data/raw/amazon_products.csv and
data/raw/amazon_categories.csv from Kaggle, "Amazon Products Dataset 2023
(1.4M Products)".

Steps (session Sun 29/11): join category names, drop price 0 and unrated
products, keep about 10 categories, convert USD to EUR at a fixed rate,
compute discount, add the logical columns P-T, add seeded stock, sample
about 20,000 rows, write data/products.csv.
"""


def main() -> None:
    raise NotImplementedError("clean_dataset (Vincent)")


if __name__ == "__main__":
    main()
