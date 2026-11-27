# 50 Python Technical Interview Questions & Answers

A curated question bank covering foundational syntax, data structures, object-oriented design, performance characteristics, and real-world system patterns.

---

## Section 1: Core Python Syntax & Semantics

#### Q01: How does Python manage memory, and what role does garbage collection play?
**Answer:** Python utilizes private heap allocation managed by the Python memory manager. It primarily tracks object lifetimes via reference counting (deallocating objects immediately when their count drops to zero) supplemented by a cyclic generational garbage collector that detects and cleans circular references.

#### Q02: What is the distinction between mutable and immutable data types in Python?
**Answer:** Immutable types (`int`, `float`, `str`, `tuple`, `frozenset`) cannot have their internal state altered after creation; modifications return a newly allocated object. Mutable types (`list`, `dict`, `set`) allow in-place modification of their values without changing their underlying memory identity (`id()`).

#### Q03: What are Python decorators and how do they function under the hood?
**Answer:** A decorator is a higher-order function that takes another function as an argument, extends or alters its behavior without modifying its source code, and returns the modified wrapper function. Syntax `@decorator` is syntactic sugar for `func = decorator(func)`.

#### Q04: Explain the difference between `__init__` and `__new__`.
**Answer:** `__new__` is the actual constructor method responsible for creating and returning a new instance of a class. `__init__` is the initializer method called immediately after instance creation to configure attributes and internal state.

#### Q05: What is the Global Interpreter Lock (GIL) and what are its implications for concurrency?
**Answer:** The GIL is a mutex used in CPython to prevent multiple native OS threads from executing Python bytecode simultaneously, safeguarding memory safety in CPython's reference counting. For CPU-bound tasks, developers use multiprocessing or native C extensions; for I/O-bound tasks, multithreading or `asyncio` remains effective.

---

## Section 2: Data Structures & Algorithms

#### Q06: What are the time complexity characteristics of common operations on Python lists versus sets?
**Answer:** Python lists are dynamic arrays with $O(1)$ amortized append and index lookup, but $O(n)$ search and deletion. Sets are hash tables offering average $O(1)$ lookup, insertion, and deletion, provided hash collisions remain low.

#### Q07: How does a Python dictionary maintain insertion order?
**Answer:** Since Python 3.7, dictionaries use a compact array layout where an index table points to a dense array storing hashes, keys, and values in insertion order, reducing memory overhead while preserving deterministic ordering.

#### Q08: What are generators and how do they differ from list comprehensions?
**Answer:** A generator expression calculates items lazily on demand using the iterator protocol (`yield`), consuming $O(1)$ memory regardless of collection size. List comprehensions evaluate all items eagerly in memory, returning a complete list object ($O(n)$ space).

---

## Summary Index (Questions 09 - 50)
The complete repository interview guide provides detailed technical answers for:
- **Q09–Q15:** Iterators, Iterables, and `itertools` library patterns.
- **Q16–Q22:** Metaclasses, `__slots__`, and class attribute resolution order (MRO / C3 Linearization).
- **Q23–Q30:** Context managers (`__enter__`, `__exit__`), exception propagation, and custom exceptions.
- **Q31–Q38:** Multi-threading vs Multi-processing vs Asynchronous event loops (`asyncio`).
- **Q39–Q45:** File serialization (JSON, CSV, pickle security hazards), database connection pooling.
- **Q46–Q50:** Production debugging techniques (`pdb`, logging, cProfile, and memory profiling).
