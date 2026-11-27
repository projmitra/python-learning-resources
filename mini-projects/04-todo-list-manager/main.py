"""
Mini-Project 04: To-Do List Manager
Task lifecycle manager with status transitions and priority ordering.
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    task_id: int
    title: str
    priority: str # 'High', 'Medium', 'Low'
    is_completed: bool = False

class TaskManager:
    def __init__(self):
        self.tasks: list[Task] = []
        self._next_id: int = 1

    def create_task(self, title: str, priority: str = "Medium") -> Task:
        task = Task(task_id=self._next_id, title=title, priority=priority)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def complete_task(self, task_id: int) -> bool:
        for t in self.tasks:
            if t.task_id == task_id:
                t.is_completed = True
                return True
        return False

    def list_pending(self) -> list[Task]:
        return [t for t in self.tasks if not t.is_completed]

if __name__ == "__main__":
    tm = TaskManager()
    t1 = tm.create_task("Review Module 04: Data Structures", "High")
    t2 = tm.create_task("Implement Practice Exercise 15", "Medium")
    tm.complete_task(t1.task_id)
    print("Pending Tasks Count:", len(tm.list_pending()))
    print("First Pending Task:", tm.list_pending()[0].title)
