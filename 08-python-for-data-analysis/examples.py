"""
Module 08: Python for Data Analysis
Demonstrating statistical computation, aggregation, and data profiling without external dependencies.
"""
import math

def calculate_column_statistics(values: list[float]) -> dict:
    if not values:
        return {"count": 0, "mean": 0.0, "std_dev": 0.0, "min": 0.0, "max": 0.0}
    
    n = len(values)
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n if n > 1 else 0.0
    std_dev = math.sqrt(variance)
    
    return {
        "count": n,
        "mean": round(mean, 2),
        "std_dev": round(std_dev, 2),
        "min": round(min(values), 2),
        "max": round(max(values), 2)
    }

def group_and_aggregate(records: list[dict], group_key: str, value_key: str) -> dict:
    grouped: dict[str, list[float]] = {}
    for r in records:
        gk = str(r.get(group_key, "Unknown"))
        val = float(r.get(value_key, 0.0))
        grouped.setdefault(gk, []).append(val)
    
    return {k: calculate_column_statistics(v) for k, v in grouped.items()}

if __name__ == "__main__":
    dataset = [
        {"department": "CSE", "score": 88.5},
        {"department": "CSE", "score": 92.0},
        {"department": "ECE", "score": 79.0},
        {"department": "ECE", "score": 84.5},
        {"department": "CSE", "score": 95.0}
    ]
    summary = group_and_aggregate(dataset, "department", "score")
    print("Departmental Statistics:", summary)
