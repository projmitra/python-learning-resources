"""
Optional Module: Pandas Data Manipulation
Demonstrating DataFrame manipulation, grouping, filtering, and aggregation.
"""
import pandas as pd

def demonstrate_pandas_pipeline() -> dict:
    # 1. In-memory synthetic student project dataset
    raw_data = {
        "student_id": [101, 102, 103, 104, 105, 106],
        "department": ["CSE", "CSE", "ECE", "CSE", "ECE", "MECH"],
        "project_domain": ["GenAI", "Vision", "Embedded", "NLP", "Robotics", "CAD"],
        "viva_score": [88, 92, 79, 85, 90, 74]
    }
    df = pd.DataFrame(raw_data)
    
    # 2. Filtering & Transformations
    high_scorers = df[df["viva_score"] >= 85]
    
    # 3. Grouped Aggregation
    dept_summary = df.groupby("department")["viva_score"].agg(["count", "mean", "max"]).reset_index()
    
    return {
        "total_records": len(df),
        "high_scorer_count": len(high_scorers),
        "cse_average": float(round(dept_summary[dept_summary["department"] == "CSE"]["mean"].values[0], 2))
    }

if __name__ == "__main__":
    res = demonstrate_pandas_pipeline()
    print("Pandas Pipeline Verified:", res)
