"""
Module 02: Control Flow & Iteration
Demonstrating conditionals, loop control, and iteration helpers.
"""

def evaluate_performance(scores: list[int]) -> dict:
    grades = []
    passing_threshold = 40
    distinction_threshold = 75

    for idx, score in enumerate(scores, start=1):
        if score >= distinction_threshold:
            grade = "Distinction"
        elif score >= passing_threshold:
            grade = "Pass"
        else:
            grade = "Remedial"
        grades.append((idx, score, grade))

    summary = {
        "total_evaluated": len(scores),
        "distinctions": sum(1 for _, _, g in grades if g == "Distinction"),
        "remedials": sum(1 for _, _, g in grades if g == "Remedial")
    }
    return summary

if __name__ == "__main__":
    test_scores = [92, 67, 34, 88, 45, 29]
    res = evaluate_performance(test_scores)
    print("Performance Evaluation:", res)
