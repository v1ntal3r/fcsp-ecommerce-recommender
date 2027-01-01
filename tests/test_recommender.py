from types import SimpleNamespace
from src.recommend.recommender import Recommender

mouse = SimpleNamespace(name="Mouse", price=20, rating=4.2)
keyboard = SimpleNamespace(name="Keyboard", price=40, rating=4.8)
monitor = SimpleNamespace(name="Monitor", price=100, rating=5.0)

manager = SimpleNamespace(get_all=lambda: [mouse, keyboard, monitor])
recommender = Recommender(manager)

def test_within_budget():
    products = recommender.within_budget(50, 2)
    assert products == [keyboard, mouse]

    products=recommender.within_budget(10,2)
    assert products == []

def test_top_rated():
    products = recommender.top_rated(2, 4.5)
    assert products == [monitor, keyboard]

    products = recommender.top_rated(2,4.9)
    assert products == [monitor]