"""
50 Original Python Practice Exercise Solutions
Pure Python 3 standard library implementations.
"""
import math
import json
import csv
import io
from typing import Any, Callable

# 01-05
def safe_sum(a: Any, b: Any) -> float:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both operands must be numeric.")
    return round(float(a + b), 4)

def celsius_to_fahrenheit(c: float) -> float:
    return round((c * 9.0 / 5.0) + 32.0, 2)

def reverse_string(s: str) -> str:
    return s[::-1]

def count_vowels(s: str) -> int:
    return sum(1 for ch in s.lower() if ch in "aeiou")

def simple_interest(p: float, r: float, t: float) -> float:
    return round((p * r * t) / 100.0, 2)

# 06-10
def is_even(n: int) -> bool:
    return (n % 2) == 0

def clamp(x: float, min_val: float, max_val: float) -> float:
    return max(min_val, min(max_val, x))

def bitwise_is_odd(n: int) -> bool:
    return bool(n & 1)

def compound_interest(p: float, r: float, n: int, t: float) -> float:
    return round(p * ((1.0 + (r / n)) ** (n * t)), 2)

def safe_int(s: str, default: int = 0) -> int:
    try:
        return int(s)
    except (ValueError, TypeError):
        return default

# 11-15
def is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def letter_grade(score: float) -> str:
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

def find_quadrant(x: float, y: float) -> int:
    if x > 0 and y > 0: return 1
    if x < 0 and y > 0: return 2
    if x < 0 and y < 0: return 3
    if x > 0 and y < 0: return 4
    return 0

def is_valid_triangle(a: float, b: float, c: float) -> bool:
    return (a + b > c) and (a + c > b) and (b + c > a)

def classify_bmi(weight_kg: float, height_m: float) -> str:
    bmi = weight_kg / (height_m ** 2)
    if bmi < 18.5: return "Underweight"
    if bmi < 25.0: return "Normal"
    if bmi < 30.0: return "Overweight"
    return "Obese"

# 16-20
def factorial(n: int) -> int:
    if n < 0: raise ValueError("Negative input.")
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

def fibonacci(n: int) -> list[int]:
    if n <= 0: return []
    if n == 1: return [0]
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq

def is_prime(n: int) -> bool:
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def collatz_steps(n: int) -> int:
    steps = 0
    curr = n
    while curr > 1:
        curr = (curr // 2) if (curr % 2 == 0) else (3 * curr + 1)
        steps += 1
    return steps

def multiplication_table(n: int, limit: int = 10) -> list[int]:
    return [n * i for i in range(1, limit + 1)]

# 21-25
def variable_mean(*args: float) -> float:
    if not args: return 0.0
    return round(sum(args) / len(args), 2)

def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]

def invert_dict(mapping: dict[Any, Any]) -> dict[Any, list[Any]]:
    inverted: dict[Any, list[Any]] = {}
    for k, v in mapping.items():
        inverted.setdefault(v, []).append(k)
    return inverted

def deduplicate_ordered(items: list[Any]) -> list[Any]:
    seen = set()
    out = []
    for it in items:
        if it not in seen:
            seen.add(it)
            out.append(it)
    return out

def memoized_fib(n: int, _cache: dict = {0: 0, 1: 1}) -> int:
    if n not in _cache:
        _cache[n] = memoized_fib(n - 1, _cache) + memoized_fib(n - 2, _cache)
    return _cache[n]

# 26-30
def flatten(nested: list[list[Any]]) -> list[Any]:
    return [item for sub in nested for item in sub]

def chunk_list(items: list[Any], chunk_size: int) -> list[list[Any]]:
    if chunk_size <= 0: return [items]
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]

def cumulative_sum(numbers: list[float]) -> list[float]:
    res = []
    total = 0
    for num in numbers:
        total += num
        res.append(total)
    return res

def second_largest(numbers: list[float]) -> float:
    unique = sorted(list(set(numbers)))
    if len(unique) < 2:
        raise ValueError("Need at least two unique numbers.")
    return unique[-2]

def list_intersection(a: list[Any], b: list[Any]) -> list[Any]:
    set_b = set(b)
    seen = set()
    res = []
    for item in a:
        if item in set_b and item not in seen:
            seen.add(item)
            res.append(item)
    return res

# 31-35
def word_frequency(sentence: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for w in sentence.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

def merge_sum_dicts(d1: dict[str, float], d2: dict[str, float]) -> dict[str, float]:
    merged = dict(d1)
    for k, v in d2.items():
        merged[k] = merged.get(k, 0.0) + v
    return merged

def jaccard_similarity(s1: set, s2: set) -> float:
    union = s1 | s2
    if not union: return 1.0
    return round(len(s1 & s2) / len(union), 4)

def filter_threshold(d: dict[str, float], threshold: float) -> dict[str, float]:
    return {k: v for k, v in d.items() if v > threshold}

def group_by(items: list[Any], key_fn: Callable[[Any], Any]) -> dict[Any, list[Any]]:
    grouped: dict[Any, list[Any]] = {}
    for it in items:
        k = key_fn(it)
        grouped.setdefault(k, []).append(it)
    return grouped

# 36-40
class BankAccount:
    def __init__(self, initial: float = 0.0):
        self._balance = max(0.0, initial)

    def deposit(self, amt: float) -> float:
        if amt > 0: self._balance += amt
        return self._balance

    def withdraw(self, amt: float) -> float:
        if 0 < amt <= self._balance:
            self._balance -= amt
        return self._balance

    @property
    def balance(self) -> float:
        return self._balance

class Rectangle:
    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0: raise ValueError("Invalid dimensions.")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

class Employee:
    def __init__(self, name: str, base_salary: float):
        self.name = name
        self.base_salary = base_salary

    def total_compensation(self) -> float:
        return self.base_salary

class Developer(Employee):
    def __init__(self, name: str, base_salary: float, bonus: float):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def total_compensation(self) -> float:
        return self.base_salary + self.bonus

class Stack:
    def __init__(self):
        self._items = []

    def push(self, item): self._items.append(item)
    def pop(self): return self._items.pop() if self._items else None
    def peek(self): return self._items[-1] if self._items else None
    def is_empty(self): return len(self._items) == 0

class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item): self._items.append(item)
    def dequeue(self): return self._items.pop(0) if self._items else None
    def is_empty(self): return len(self._items) == 0

# 41-45
def count_buffer_lines(text: str) -> int:
    return len(text.splitlines()) if text else 0

def parse_csv_string(csv_data: str) -> list[dict]:
    reader = csv.DictReader(io.StringIO(csv_data))
    return list(reader)

def extract_json_key(json_str: str, key_path: str) -> Any:
    try:
        data = json.loads(json_str)
        for part in key_path.split("."):
            data = data[part]
        return data
    except Exception:
        return None

def wrap_text(text: str, max_width: int) -> str:
    words = text.split()
    lines = []
    current_line: list[str] = []
    current_len = 0
    for w in words:
        if current_len + len(w) + (1 if current_line else 0) <= max_width:
            current_line.append(w)
            current_len += len(w) + (1 if current_line else 0)
        else:
            if current_line: lines.append(" ".join(current_line))
            current_line = [w]
            current_len = len(w)
    if current_line: lines.append(" ".join(current_line))
    return "\n".join(lines)

def filter_log_severity(log_lines: list[str]) -> list[str]:
    return [l for l in log_lines if "[ERROR]" in l or "[WARNING]" in l]

# 46-50
def mean_and_median(numbers: list[float]) -> tuple[float, float]:
    if not numbers: return (0.0, 0.0)
    mean_val = round(sum(numbers) / len(numbers), 2)
    s = sorted(numbers)
    n = len(s)
    mid = n // 2
    median_val = s[mid] if (n % 2 != 0) else round((s[mid - 1] + s[mid]) / 2.0, 2)
    return (mean_val, median_val)

def normalize_vector(v: list[float]) -> list[float]:
    min_v, max_v = min(v), max(v)
    if min_v == max_v: return [0.0 for _ in v]
    return [round((x - min_v) / (max_v - min_v), 4) for x in v]

def euclidean_dist(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    return round(math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2), 4)

def categorize_ext(filename: str) -> str:
    ext = filename[filename.rfind("."):].lower() if "." in filename else ""
    if ext in {".pdf", ".docx", ".txt"}: return "document"
    if ext in {".png", ".jpg", ".jpeg"}: return "image"
    if ext in {".py", ".ipynb", ".sql"}: return "code"
    return "other"

def plan_dry_run(filenames: list[str]) -> dict:
    return {
        "dry_run": True,
        "planned_actions": [{"file": f, "category": categorize_ext(f)} for f in filenames]
    }

if __name__ == "__main__":
    print("All 50 Exercise Solutions Loaded & Syntactically Verified!")
