"""Artificial network data for notebook 7.

NOTHING IN THIS FILE IS REAL. We invent 15 ice cream flavours and count how
often two flavours were ordered together. That gives a network:

    node = a flavour
    edge = two flavours that customers like to combine

Two things to import in your app:

    from fake_network import load_flavours, load_pairs
"""

from itertools import combinations

import numpy as np
import pandas as pd

# flavour: (group, popularity)
_FLAVOURS = {
    "Vanilla": ("Classic", 1.00),
    "Chocolate": ("Classic", 0.95),
    "Strawberry": ("Classic", 0.80),
    "Stracciatella": ("Classic", 0.60),
    "Lemon": ("Fruit", 0.55),
    "Mango": ("Fruit", 0.50),
    "Raspberry": ("Fruit", 0.45),
    "Passion fruit": ("Fruit", 0.30),
    "Pistachio": ("Nutty", 0.65),
    "Hazelnut": ("Nutty", 0.50),
    "Peanut butter": ("Nutty", 0.30),
    "Caramel": ("Indulgent", 0.60),
    "Cookie dough": ("Indulgent", 0.55),
    "Brownie": ("Indulgent", 0.40),
    "Coffee": ("Indulgent", 0.35),
}

GROUPS = ["Classic", "Fruit", "Nutty", "Indulgent"]

# Flavours from the same group are combined more often than others.
_SAME_GROUP = 3.0
# A few pairs that people love even though the groups differ.
_FAMOUS = {
    ("Vanilla", "Caramel"): 3.0,
    ("Chocolate", "Hazelnut"): 3.5,
    ("Chocolate", "Brownie"): 3.0,
    ("Strawberry", "Raspberry"): 2.5,
    ("Vanilla", "Coffee"): 2.5,
    ("Lemon", "Pistachio"): 2.0,
}
_MIN_ORDERS = 40


def load_flavours():
    """One row per flavour: the nodes of the network.

    Columns:
        flavour  the name, for example "Vanilla"
        group    "Classic", "Fruit", "Nutty" or "Indulgent"
        scoops   scoops sold in 2025
    """
    rng = np.random.default_rng(7)
    rows = []
    for flavour, (group, popularity) in _FLAVOURS.items():
        scoops = 60_000 * popularity * rng.normal(1, 0.08)
        rows.append({"flavour": flavour, "group": group, "scoops": int(round(scoops, -2))})
    return pd.DataFrame(rows)


def load_pairs():
    """One row per pair of flavours that was ordered together: the edges.

    Columns:
        flavour_a  the first flavour
        flavour_b  the second flavour
        orders     how many orders in 2025 contained both flavours
    """
    rng = np.random.default_rng(11)
    rows = []
    for a, b in combinations(_FLAVOURS, 2):
        group_a, popularity_a = _FLAVOURS[a]
        group_b, popularity_b = _FLAVOURS[b]
        liking = _SAME_GROUP if group_a == group_b else 1.0
        liking = liking * _FAMOUS.get((a, b), 1.0)
        orders = 90 * popularity_a * popularity_b * liking * rng.lognormal(0, 0.5)
        if orders >= _MIN_ORDERS:
            rows.append({"flavour_a": a, "flavour_b": b, "orders": int(round(orders))})
    pairs = pd.DataFrame(rows)
    return pairs.sort_values("orders", ascending=False, ignore_index=True)
