"""
Module 01: Python Fundamentals
Demonstrating variables, arithmetic operations, type casting, and formatted strings.
"""

def demonstrate_fundamentals():
    # 1. Variables and Types
    student_name: str = "Aarav Sharma"
    current_semester: int = 6
    grade_point_average: float = 8.75
    is_enrolled: bool = True

    print(f"Student: {student_name}")
    print(f"Semester: {current_semester} | GPA: {grade_point_average} | Active: {is_enrolled}")

    # 2. Arithmetic & Type Casting
    raw_score_str = "88"
    converted_score = int(raw_score_str)
    bonus = 5
    final_score = converted_score + bonus
    print(f"Calculated Score: {final_score} (Type: {type(final_score).__name__})")

    # 3. String Manipulation
    institution = " Indian Institute of Information Technology "
    cleaned_institution = institution.strip().upper()
    print(f"Cleaned Institution: {cleaned_institution}")

    return {
        "student": student_name,
        "score": final_score,
        "institution": cleaned_institution
    }

if __name__ == "__main__":
    demonstrate_fundamentals()
