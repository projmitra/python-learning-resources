"""
Module 03: Functions & Modular Design
Demonstrating argument packing, keyword arguments, and pure functions.
"""
from typing import Callable, Any

def apply_discount(base_price: float, discount_percent: float = 10.0) -> float:
    """Calculates discounted price ensuring non-negative values."""
    if base_price < 0 or discount_percent < 0:
        raise ValueError("Price and discount must be non-negative.")
    discount_factor = 1.0 - (discount_percent / 100.0)
    return round(max(0.0, base_price * discount_factor), 2)

def aggregate_catalog_metrics(*items: dict[str, Any], transformer: Callable[[float], float] = lambda x: x) -> dict:
    """Aggregates catalog pricing metrics using functional transformer."""
    total_val = sum(transformer(item.get("price", 0.0)) for item in items)
    count = len(items)
    avg_val = round(total_val / count, 2) if count > 0 else 0.0
    return {"count": count, "total": round(total_val, 2), "average": avg_val}

if __name__ == "__main__":
    sample_items = [
        {"id": "proj-1", "price": 499.0},
        {"id": "proj-2", "price": 699.0},
        {"id": "proj-3", "price": 299.0}
    ]
    res = aggregate_catalog_metrics(*sample_items, transformer=lambda p: apply_discount(p, 15.0))
    print("Aggregated Metrics (15% Discount):", res)
