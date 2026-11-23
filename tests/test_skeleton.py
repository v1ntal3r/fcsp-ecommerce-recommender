"""Smoke test: every module imports. Run:  python3 -m unittest"""

import importlib
import unittest

MODULES = [
    "src.models.product", "src.models.user",
    "src.data.product_manager", "src.data.clean_dataset",
    "src.sorting.base", "src.sorting.insertion_sort",
    "src.sorting.merge_sort", "src.sorting.quick_sort",
    "src.logic.expression",
    "src.search.basic_search", "src.search.logic_search",
    "src.recommend.recommender", "src.perf.benchmark",
    "src.utils.validators", "src.gui.app",
]


class TestSkeleton(unittest.TestCase):
    def test_all_modules_import(self):
        for name in MODULES:
            with self.subTest(module=name):
                importlib.import_module(name)

    def test_sorting_classes_share_interface(self):
        from src.sorting.base import SortingAlgorithm
        from src.sorting.insertion_sort import InsertionSort
        from src.sorting.merge_sort import MergeSort
        from src.sorting.quick_sort import QuickSort
        for cls in (InsertionSort, MergeSort, QuickSort):
            self.assertTrue(issubclass(cls, SortingAlgorithm))


if __name__ == "__main__":
    unittest.main()
