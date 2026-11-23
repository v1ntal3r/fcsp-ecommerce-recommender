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
| Vincent | Data cleaning, sorting algorithms, logic engine and truth tables, logical search, performance analysis, integration |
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

Kaggle, "Amazon Products Dataset 2023 (1.4M Products)". The raw files go into `data/raw/` (ignored by Git, too big); `python3 -m src.data.clean_dataset` creates `data/products.csv`. Details on cleaning: coming with the data commit.

## Workflow

Work on your own branch, open a pull request into `main`, and run `python3 main.py` before every push.
