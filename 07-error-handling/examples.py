"""
Module 07: Error Handling & Defensive Programming
Demonstrating custom exceptions, validation gates, and safe execution.
"""

class ValidationError(Exception):
    """Raised when data fails domain validation checks."""
    pass

class ResourceNotFoundError(Exception):
    """Raised when a requested resource does not exist."""
    pass

def validate_student_record(data: dict) -> bool:
    required_keys = {"id", "email", "semester"}
    missing = required_keys - set(data.keys())
    if missing:
        raise ValidationError(f"Missing required fields: {', '.join(sorted(missing))}")
    
    if "@" not in data["email"] or "." not in data["email"]:
        raise ValidationError(f"Invalid email address provided: {data['email']}")
    
    if not (1 <= data["semester"] <= 8):
        raise ValidationError(f"Semester must be between 1 and 8. Got: {data['semester']}")
    
    return True

def safe_process_record(data: dict) -> dict:
    try:
        validate_student_record(data)
        return {"status": "success", "record_id": data["id"]}
    except ValidationError as ve:
        return {"status": "validation_failure", "error": str(ve)}
    except Exception as e:
        return {"status": "system_error", "error": f"Unexpected error: {str(e)}"}

if __name__ == "__main__":
    valid_record = {"id": "STU101", "email": "student@college.edu", "semester": 6}
    invalid_record = {"id": "STU102", "email": "bad_email", "semester": 12}
    print("Valid test:", safe_process_record(valid_record))
    print("Invalid test:", safe_process_record(invalid_record))
