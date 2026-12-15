# E-commerce Product Recommender

FCSP 1382 final project (Modul University Vienna, Fall 2026). A tkinter app that loads 20,000 real Amazon products, lets customers and managers browse, search, sort and filter them with logical rules, recommends products, and measures how our own sorting algorithms perform.

## Run it

```bash
pip3 install -r requirements.txt
python3 main.py              # start the app
python3 -m pytest            # run all tests
```

Needs Python 3.11 or newer (tkinter comes with Python).

## Team

| Person | Area |
| --- | --- |
| Vincent | Data cleaning, sorting algorithms, logic engine and truth tables, logical and binary search, performance analysis, integration, project structure |
| Danis | Recommendations, GUI |
| Erris | Product class, adding/editing/deleting products, saving to CSV |
| Nare | Users and login, input validation, basic search, export |

## Project structure

```
main.py                 start the app
data/                   products.csv (cleaned), users.csv, exports/
src/models/             Product, User/Customer/Manager
src/data/               clean_dataset.py, explore_dataset.py, ProductManager
src/sorting/            SortingAlgorithm (abstract), InsertionSort, MergeSort, QuickSort
src/logic/              LogicExpression (tokenizer, parser, truth tables, equivalence)
src/search/             basic_search.py, logic_search.py (logical + binary search)
src/recommend/          Recommender
src/gui/                tkinter screens
src/perf/               benchmarks and plots
src/utils/              input validators
tests/                  tests per module
```

## Logic expressions

Each product has five logical variables, computed on the fly (not stored in the CSV):

| Variable | Meaning |
| --- | --- |
| P | price < 50 € |
| Q | rating ≥ 4.0 |
| R | discount ≥ 20 % |
| S | is a best seller |
| T | ≥ 1,000 reviews |

Operators, from strongest to weakest binding:

| Symbol | Word you can type | Meaning |
| --- | --- | --- |
| ¬ | `not` | not |
| ∧ | `and` | and |
| ∨ | `or` | or |
| → | `->` | if … then |
| ↔ | `<->` | if and only if |

Brackets work too

What you can do with an expression:
- *Sort*: products where the expression is True come first among products with the same value.
- *Search*: keep only the products where the expression is True.
- *Truth table*: all 32 combinations of P–T and the result for each.
- *Equivalence*: check whether two expressions give the same result on all 32 rows (e.g. `¬(P ∧ Q)` and `¬P ∨ ¬Q`).

## Dataset

Source: [Amazon Products Dataset 2023 (1.4M Products)](https://www.kaggle.com/datasets/asaniczka/amazon-products-dataset-2023-1-4m-products) on Kaggle (scraped in September 2023).

The raw files are too big for GitHub (359 MB), so they are not in the repo. The cleaned `data/products.csv` is, so the app runs right after cloning. To rebuild it:

1. Download the dataset from the link above (free Kaggle account needed) and unzip it.
2. Put `amazon_products.csv` and `amazon_categories.csv` into `data/raw/`.
3. Run `python3 -m src.data.clean_dataset` to create `data/products.csv`.

`python3 src/data/explore_dataset.py` shows the exploration behind our choices (data types, missing values, comparison of categories).

### Categories

We use 10 of the 248 categories: Computers & Tablets, Men's Shoes, Kids' Furniture, Camera & Photo, Video Games, Women's Clothing, Toys & Games, Sports & Fitness, Kitchen & Dining, Craft Supplies & Materials.

We picked them by hand rather than by product count. Sorting by count mostly returned very similar categories (lots of fashion), while these give a wide spread of prices (median €12 to €349), enough best sellers for the logic filters, and different product areas.

### Cleaning rules

| Step | Rule | Rows left |
| --- | --- | --- |
| Raw file | | 1,426,337 |
| Valid products | drop price = 0 and rating = 0 (0 means "missing" in this dataset) | 1,267,186 |
| Our categories | keep the 10 categories above | 94,659 |
| Sample | 2,000 random products per category, fixed seed | 20,000 |

- Prices are converted to euros at the 2023 average ECB rate (1 € = 1.0813 $), the same year as the data.
- Discount is computed from the list price. No list price means no discount, not a free product.
- Stock is not in the dataset, so it is generated (0–100, about 1 % out of stock) with a fixed seed.
- The same seed is used everywhere, so the cleaned file is the same on every run.

## Performance

Coming with the benchmark commit: timings of InsertionSort, MergeSort and QuickSort on 100 to 20,000 products, with simple and complex expressions, compared with their Big-O.

## Use of AI

Following the course syllabus, we declare our use of generative AI (Claude by Anthropic):

- **Planning:** splitting the project into parts, the schedule, and shared group docs (not graded, just for planning)
- **Learning and debugging:** explanations of concepts (recursion, parsing, truth tables, Pandas), and help finding bugs.
- **Tests and documentation:** suggestions for test cases and help with this README.


## Workflow

Work on your own branch, open a pull request into `main`, and run `python3 main.py` and `python3 -m pytest` before every push.
