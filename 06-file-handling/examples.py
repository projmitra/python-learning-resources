"""
Module 06: File I/O & Data Serialization
Demonstrating CSV and JSON file operations using context managers.
"""
import json
import csv
import io

def generate_csv_report(records: list[dict]) -> str:
    """Generates an in-memory CSV string representation."""
    if not records:
        return ""
    output = io.StringIO()
    fieldnames = list(records[0].keys())
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue()

def serialize_to_json(data: dict) -> str:
    """Serializes a dictionary to formatted JSON."""
    return json.dumps(data, indent=2, ensure_ascii=False)

def parse_json_safely(json_str: str) -> dict:
    """Parses JSON string safely."""
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as err:
        return {"error": f"Invalid JSON payload: {err}"}

if __name__ == "__main__":
    sample_data = [
        {"id": "proj-001", "name": "Document QA RAG", "category": "GenAI"},
        {"id": "proj-002", "name": "Object Tracking", "category": "Vision"}
    ]
    csv_out = generate_csv_report(sample_data)
    print("CSV Output:\n" + csv_out)
    
    json_out = serialize_to_json({"projects": sample_data, "total": len(sample_data)})
    print("JSON Output:\n" + json_out)
