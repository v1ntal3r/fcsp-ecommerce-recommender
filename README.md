# E-commerce Product Recommender

FCSP 1382 final project (Modul University Vienna, Fall 2026). A tkinter app that loads about 20,000 real Amazon products, lets customers and managers browse, search, sort and filter them with logical rules, recommends products, and measures how our own sorting algorithms perform.

## Run it

```bash
pip3 install -r requirements.txt
python3 main.py
python3 -m unittest        # smoke test: all modules import
```

Needs Python 3.11 or newer (tkinter comes with Python).

## Team

| Person | Area |
| --- | --- |
| Vincent | Data cleaning, sorting algorithms, logic engine and truth tables, logical search, performance analysis, integration, planning of strucutre|
| Danis | Recommendations, GUI (shared with Vincent) |
| Arris | Product class, adding/editing/deleting products, saving to CSV |
| Nare | Users and login, input validation, basic search, export |

Full plan: see the group Google Doc.

## Project structure

```
main.py                 start the app
data/                   products.csv (cleaned), users.csv, exports/
src/models/             Product, User/Customer/Manager
src/data/               clean_dataset.py, ProductManager
src/sorting/            SortingAlgorithm (abstract), InsertionSort, MergeSort, QuickSort
src/logic/              LogicExpression (parser, truth tables, equivalence)
src/search/             basic_search.py, logic_search.py
src/recommend/          Recommender
src/gui/                tkinter screens
src/perf/               benchmarks and plots
src/utils/              input validators
tests/                  tests per module
```

## Dataset

Source: [Amazon Products Dataset 2023 (1.4M Products)](https://www.kaggle.com/datasets/asaniczka/amazon-products-dataset-2023-1-4m-products) on Kaggle (scraped in September 2023).(account needed)

The raw files are too big for GitHub (359 MB), so they are not in the repo. To rebuild the data: (account needed)

1. Download the dataset from the link above (free Kaggle account) and unzip it.
2. Put `amazon_products.csv` and `amazon_categories.csv` into `data/raw/`.
3. Run `python3 -m src.data.clean_dataset` to create `data/products.csv`.

`python3 src/data/explore_dataset.py` shows the exploration behind our choices (data types, missing values, comparison of categories).

We use 10 of the 248 categories, picked for a spread of prices (median €12 to €349), enough best sellers for the logic filters, and different product areas: Computers & Tablets, Men's Shoes, Kids' Furniture, Camera & Photo, Video Games, Women's Clothing, Toys & Games, Sports & Fitness, Kitchen & Dining, Craft Supplies & Materials.

This is picked through us not through some algorythm or sorting mechanism, because these returend a lot of similar categoreis as the ones with the most products and interactions 

Cleaning rules: coming with the `clean_dataset.py` commit.

## Workflow

Work on your own branch, open a pull request into `main`, and run `python3 main.py` before every push.
