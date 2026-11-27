"""
Module 05: Object-Oriented Programming
Demonstrating encapsulation, inheritance, and dataclasses.
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class ProjectMetadata:
    project_id: str
    title: str
    category: str
    base_price: float

class AcademicProject:
    def __init__(self, metadata: ProjectMetadata, author: str):
        self.metadata = metadata
        self.author = author
        self._is_verified: bool = False

    def verify_submission(self) -> None:
        """Encapsulated verification method."""
        self._is_verified = True

    def calculate_final_price(self, student_discount: float = 0.0) -> float:
        discount = max(0.0, min(100.0, student_discount))
        return round(self.metadata.base_price * (1.0 - (discount / 100.0)), 2)

    def summary(self) -> str:
        status = "Verified" if self._is_verified else "Pending Review"
        return f"[{self.metadata.project_id}] {self.metadata.title} ({self.metadata.category}) - {status}"

class CapstonePackage(AcademicProject):
    """Specialized Capstone project including viva documentation."""
    def __init__(self, metadata: ProjectMetadata, author: str, viva_questions_count: int):
        super().__init__(metadata, author)
        self.viva_questions_count = viva_questions_count

    def summary(self) -> str:
        base_sum = super().summary()
        return f"{base_sum} [Includes {self.viva_questions_count} Viva Questions]"

if __name__ == "__main__":
    meta = ProjectMetadata("proj-001", "AI Resume Scanner", "NLP", 499.0)
    capstone = CapstonePackage(meta, "Dr. K. V. Rao", 25)
    capstone.verify_submission()
    print(capstone.summary())
    print("Student Price (20% off): ₹", capstone.calculate_final_price(20.0))
