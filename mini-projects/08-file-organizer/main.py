"""
Mini-Project 08: Safe File Organizer
Defensively categorizes files with dry-run support.
"""
from dataclasses import dataclass

@dataclass
class MoveRule:
    category: str
    extensions: set[str]

class FileOrganizer:
    def __init__(self):
        self.rules = [
            MoveRule("documents", {".pdf", ".docx", ".txt"}),
            MoveRule("images", {".png", ".jpg", ".jpeg"}),
            MoveRule("code", {".py", ".ipynb", ".sql"}),
            MoveRule("data", {".csv", ".json", ".xlsx"})
        ]

    def categorize_filename(self, filename: str) -> str:
        ext = filename[filename.rfind("."):].lower() if "." in filename else ""
        for rule in self.rules:
            if ext in rule.extensions:
                return rule.category
        return "miscellaneous"

    def plan_organization(self, filenames: list[str]) -> list[dict]:
        return [
            {"filename": f, "destination_folder": self.categorize_filename(f)}
            for f in filenames
        ]

if __name__ == "__main__":
    org = FileOrganizer()
    files = ["thesis_report.pdf", "main_model.py", "results_plot.png", "dataset.csv"]
    plan = org.plan_organization(files)
    print("Organization Plan:")
    for item in plan:
        print(f"  {item['filename']} -> /{item['destination_folder']}/")
