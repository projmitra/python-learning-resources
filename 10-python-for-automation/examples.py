"""
Module 10: Safe Practical Automation
Demonstrating safe file categorization logic with dry-run capabilities.
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class PlannedOperation:
    source_file: str
    target_category: str
    destination: str

def plan_file_categorization(filenames: list[str]) -> list[PlannedOperation]:
    extension_rules = {
        "documents": {".pdf", ".docx", ".txt", ".md"},
        "images": {".png", ".jpg", ".jpeg", ".svg"},
        "code": {".py", ".ipynb", ".json", ".sql"},
        "archives": {".zip", ".tar", ".gz"}
    }
    
    operations = []
    for fname in filenames:
        ext = fname[fname.rfind("."):].lower() if "." in fname else ""
        category = "miscellaneous"
        for cat, valid_exts in extension_rules.items():
            if ext in valid_exts:
                category = cat
                break
        
        operations.append(PlannedOperation(
            source_file=fname,
            target_category=category,
            destination=f"{category}/{fname}"
        ))
    return operations

def execute_automation_plan(operations: list[PlannedOperation], dry_run: bool = True) -> dict:
    manifest = []
    for op in operations:
        action = f"[DRY-RUN] Planned move: {op.source_file} -> {op.destination}" if dry_run else f"[EXECUTED] Moved: {op.source_file} -> {op.destination}"
        manifest.append(action)
    
    return {
        "dry_run": dry_run,
        "total_operations": len(operations),
        "manifest": manifest
    }

if __name__ == "__main__":
    test_files = ["report.pdf", "script.py", "diagram.png", "data.json", "dataset.zip", "notes.txt"]
    plan = plan_file_categorization(test_files)
    result = execute_automation_plan(plan, dry_run=True)
    print(f"Executed Safe Plan ({result['total_operations']} files):")
    for item in result["manifest"]:
        print(" ", item)
