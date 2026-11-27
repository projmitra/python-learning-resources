# ProjMitra — Python Learning Resources

Welcome to the **ProjMitra Python Learning & Educational Resources Repository**, a structured, hands-on educational curriculum designed to guide engineering students and aspiring software developers from foundational programming concepts to practical software engineering, data analysis, and automation.

---

## 🎯 Repository Purpose & Educational Mission

This repository provides an open, reference-grade programming curriculum designed to support undergraduate and postgraduate students building a solid technical foundation for academic projects, capstone implementations, and software development careers.

All materials emphasize:
- **Zero-Dependency Core:** The foundational curriculum (Modules 01–10) and all 10 mini-projects run 100% on standard Python 3.9+ without third-party packages.
- **Clean Architecture:** Standard coding practices adhering strictly to PEP 8 standards with type hints and docstrings.
- **Hands-On Code:** Runnable, self-contained Python examples for every single module.
- **Problem Solving:** 50 progressive algorithmic practice challenges with automated test cases and complete solutions.
- **Safe Automation:** Defensive programming patterns with safe `--dry-run` simulation defaults.
- **Optional Industry-Standard Libraries:** Modular extension modules covering NumPy, Pandas, Matplotlib, and Scikit-learn for data science tracks.

---

## 🗺️ 30-Day Python Learning Roadmap

Accelerate your learning with our structured day-by-day roadmap in [`resources/30-day-learning-roadmap.md`](./resources/30-day-learning-roadmap.md):
- **Phase 1 (Days 01–07):** Syntax, Variables, Control Flow & Functions -> *Calculator & Guessing Game*
- **Phase 2 (Days 08–14):** Data Structures (Lists, Sets, Dicts) & OOP -> *Expense Tracker & Contact Book*
- **Phase 3 (Days 15–21):** File I/O, CSV, JSON & Defensive Error Handling -> *CSV Analyzer & Safe File Organizer*
- **Phase 4 (Days 22–27):** Numerical Statistics & Machine Learning Basics -> *Metrics Dashboard & ML Classifier*
- **Phase 5 (Days 28–30):** Automated Testing, Git Workflows & Capstone Preparation -> *Unit Test Suite & Final Project*

---

## 📚 Core Learning Modules (Zero External Dependencies)

| Module | Topic | Core Focus |
| :--- | :--- | :--- |
| **[01-python-fundamentals](./01-python-fundamentals)** | Core Syntax & Variables | Typing, arithmetic, I/O operations, type casting |
| **[02-control-flow](./02-control-flow)** | Logic & Iteration | Conditionals, while/for loops, iterators, range, enumerate |
| **[03-functions-and-modules](./03-functions-and-modules)** | Modular Programming | Pure functions, scope, `*args`/`**kwargs`, module packaging |
| **[04-data-structures](./04-data-structures)** | Built-in Collections | Lists, tuples, dictionaries, sets, memory efficiency |
| **[05-object-oriented-programming](./05-object-oriented-programming)** | OOP & Design Patterns | Classes, inheritance, polymorphism, encapsulation, dataclasses |
| **[06-file-handling](./06-file-handling)** | Persistence & Serialization | File I/O, CSV parsing, JSON serialization, context managers |
| **[07-error-handling](./07-error-handling)** | Robustness & Debugging | Custom exceptions, defensive blocks, logging, traceback audit |
| **[08-python-for-data-analysis](./08-python-for-data-analysis)** | Data Processing | Tabular computation, statistical metrics, group-by aggregation |
| **[09-python-for-machine-learning](./09-python-for-machine-learning)** | Applied ML Essentials | Feature normalization, train-test splitting, classification metrics |
| **[10-python-for-automation](./10-python-for-automation)** | Task Automation | Filesystem scripts, extension routing, dry-run safety |

---

## 📦 Optional Industry-Standard Library Modules

For students pursuing advanced Data Science, Artificial Intelligence, or Machine Learning specializations, we provide optional extension modules in [`optional-libraries/`](./optional-libraries):

| Extension Module | Library | Topics Covered |
| :--- | :--- | :--- |
| **[01-numpy](./optional-libraries/01-numpy)** | NumPy | Multidimensional arrays, vectorization, linear algebra |
| **[02-pandas](./optional-libraries/02-pandas)** | Pandas | DataFrames, CSV manipulation, filtering, aggregation |
| **[03-matplotlib](./optional-libraries/03-matplotlib)** | Matplotlib | Headless 2D charting, bar graphs, histograms, subplots |
| **[04-scikit-learn](./optional-libraries/04-scikit-learn)** | Scikit-learn | Supervised classification, scaling, train-test pipelines |

To install optional libraries:
```bash
python -m pip install -r optional-libraries/requirements-optional.txt
```

---

## 🛠️ Standalone Mini-Projects Directory

Located in [`mini-projects/`](./mini-projects), each project is self-contained with its own documentation and runnable script:
1. **[01-calculator](./mini-projects/01-calculator):** Arithmetic parser and CLI calculator with division-by-zero protection.
2. **[02-number-guessing-game](./mini-projects/02-number-guessing-game):** Algorithmic binary clue engine and attempt manager.
3. **[03-expense-tracker](./mini-projects/03-expense-tracker):** Outlay categorization and budget aggregation engine.
4. **[04-todo-list-manager](./mini-projects/04-todo-list-manager):** Task lifecycle scheduler with priority filtering.
5. **[05-quiz-application](./mini-projects/05-quiz-application):** Academic multiple-choice questionnaire assessment engine.
6. **[06-contact-book](./mini-projects/06-contact-book):** Address directory with syntax format validation and search indexing.
7. **[07-csv-data-analyzer](./mini-projects/07-csv-data-analyzer):** Zero-dependency statistical analyzer for CSV tables.
8. **[08-file-organizer](./mini-projects/08-file-organizer):** Defensive directory organizer with safe `--dry-run` simulation mode.
9. **[09-data-visualization-dashboard](./mini-projects/09-data-visualization-dashboard):** Terminal-based ASCII frequency distribution chart generator.
10. **[10-machine-learning-demo](./mini-projects/10-machine-learning-demo):** Pure-Python nearest-centroid supervised classification demonstration.

---

## 📝 Practice Exercises & Technical Interview Bank

- **[50 Practice Exercises & Solutions](./exercises):** 50 progressive programming challenges with verified solutions in [`exercises/solutions.py`](./exercises/solutions.py).
- **[50 Technical Interview Questions & Answers](./interview-preparation):** Curated interview questions covering memory management, CPython internals, complexity, and systems patterns.

---

## 🚀 Getting Started

### Prerequisites
- Standard **Python 3.9+** (Tested on Python 3.10, 3.11, 3.12, and 3.14).

### Running Core Modules
```bash
# Clone the repository
git clone https://github.com/projmitra/python-learning-resources.git
cd python-learning-resources

# Run any module example
python 01-python-fundamentals/examples.py

# Run all automated tests
python tests/test_all_components.py
```

---

## 🎓 ProjMitra Academic Ecosystem

ProjMitra helps engineering and computer science students excel in their final-year capstone submissions:
- **Official Platform:** [projmitra.in](https://projmitra.in?utm_source=github&utm_medium=referral&utm_campaign=python_learning_resources)
- **Ready-Made Capstone Projects:** [Explore 100 Verified Projects](https://projmitra.in/ready-made-projects?utm_source=github&utm_medium=referral&utm_campaign=python_learning_resources)
- **Educational Guides & Viva Voce Preparation:** [ProjMitra Guides](https://projmitra.in/guides?utm_source=github&utm_medium=referral&utm_campaign=python_learning_resources)
- **Free 100 Project Blueprints (GitHub):** [final-year-project-ideas](https://github.com/projmitra/final-year-project-ideas)

> **Important Distinction:** Free educational blueprints and learning materials provide architectural specifications and foundational concepts for student self-study. Production-ready submission kits (complete source code archives, formatted IEEE reports, and presentation slide decks) are commercial products exclusively fulfilled on [projmitra.in](https://projmitra.in).

---

## ⚖️ Licensing & Intellectual Property

This repository operates under a dual-licensing model:
- **Educational Documentation:** Licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](./LICENSE.md).
- **Educational Source Code:** Licensed under the [MIT License](./LICENSE.md). The MIT License permits reuse, modification, and commercial redistribution of original example code under its terms.
- **Trademarks & Commercial Exclusions:** ProjMitra trademarks, brand logos, customer records, and commercial turnkey capstone packages available on [projmitra.in](https://projmitra.in) are strictly excluded from all open licenses and remain proprietary.

For full licensing details, see [`LICENSE.md`](./LICENSE.md).
