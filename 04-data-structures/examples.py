"""
Module 04: Built-in Data Structures
Demonstrating lists, sets, dicts, and comprehension idioms.
"""

def process_student_enrolments(records: list[dict]) -> dict:
    # 1. Unique domains using set comprehension
    unique_domains = {r["domain"] for r in records}

    # 2. Grouping by domain using dictionary
    domain_map: dict[str, list[str]] = {d: [] for d in unique_domains}
    for r in records:
        domain_map[r["domain"]].append(r["name"])

    # 3. Filtering high-scoring students using list comprehension
    high_performers = [r["name"] for r in records if r["score"] >= 85]

    return {
        "unique_domains": sorted(list(unique_domains)),
        "domain_counts": {k: len(v) for k, v in domain_map.items()},
        "high_performers": high_performers
    }

if __name__ == "__main__":
    raw_records = [
        {"name": "Priya", "domain": "Computer Vision", "score": 90},
        {"name": "Rahul", "domain": "NLP", "score": 78},
        {"name": "Ananya", "domain": "Computer Vision", "score": 86},
        {"name": "Siddharth", "domain": "Machine Learning", "score": 82}
    ]
    print("Processed Enrolments:", process_student_enrolments(raw_records))
