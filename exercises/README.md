# 50 Original Python Practice Exercises

A progressive challenge bank designed to build programming proficiency from basic syntax to object-oriented architecture and data processing.

## 📋 Comprehensive Exercise Index

| ID | Domain | Difficulty | Problem Title | Input Example | Expected Output |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EX-01** | Fundamentals | Beginner | Safe Numeric Summation | `safe_sum(10, 25.5)` | `35.5` |
| **EX-02** | Fundamentals | Beginner | Temperature Converter | `celsius_to_fahrenheit(100.0)` | `212.0` |
| **EX-03** | Fundamentals | Beginner | String Reversal | `reverse_string('ProjMitra')` | `'artiMojrP'` |
| **EX-04** | Fundamentals | Beginner | Vowel Counter | `count_vowels('Python Programming')` | `4` |
| **EX-05** | Fundamentals | Beginner | Simple Interest Calculation | `simple_interest(10000, 5, 2)` | `1000.0` |
| **EX-06** | Operators | Beginner | Even/Odd Checker | `is_even(42)` | `True` |
| **EX-07** | Operators | Beginner | Clamping Values | `clamp(15, 0, 10)` | `10` |
| **EX-08** | Operators | Beginner | Bitwise Parity | `bitwise_is_odd(7)` | `True` |
| **EX-09** | Operators | Beginner | Compound Interest | `compound_interest(1000, 0.05, 1, 2)` | `1102.5` |
| **EX-10** | Operators | Beginner | Safe String to Int | `safe_int('42a', default=0)` | `0` |
| **EX-11** | Conditionals | Beginner | Leap Year Evaluator | `is_leap_year(2024)` | `True` |
| **EX-12** | Conditionals | Beginner | Grade Categorization | `letter_grade(85)` | `'B'` |
| **EX-13** | Conditionals | Beginner | Quadrant Finder | `find_quadrant(-3, 5)` | `2` |
| **EX-14** | Conditionals | Intermediate | Triangle Validity | `is_valid_triangle(3, 4, 5)` | `True` |
| **EX-15** | Conditionals | Intermediate | BMI Classification | `classify_bmi(70, 1.75)` | `'Normal'` |
| **EX-16** | Loops | Beginner | Factorial Calculation | `factorial(5)` | `120` |
| **EX-17** | Loops | Beginner | Fibonacci Sequence | `fibonacci(6)` | `[0, 1, 1, 2, 3, 5]` |
| **EX-18** | Loops | Intermediate | Prime Number Test | `is_prime(29)` | `True` |
| **EX-19** | Loops | Intermediate | Collatz Conjecture Steps | `collatz_steps(6)` | `8` |
| **EX-20** | Loops | Intermediate | Multiplication Table Generator | `multiplication_table(3, 4)` | `[3, 6, 9, 12]` |
| **EX-21** | Functions | Beginner | Variable Arguments Average | `variable_mean(10, 20, 30)` | `20.0` |
| **EX-22** | Functions | Intermediate | Palindrome Checker | `is_palindrome('A man a plan a canal Panama')` | `True` |
| **EX-23** | Functions | Intermediate | Dictionary Inversion | `invert_dict({'a': 1, 'b': 2, 'c': 1})` | `{1: ['a', 'c'], 2: ['b']}` |
| **EX-24** | Functions | Intermediate | List Deduplication | `deduplicate_ordered([1, 2, 2, 3, 1, 4])` | `[1, 2, 3, 4]` |
| **EX-25** | Functions | Advanced | Memoized Fibonacci | `memoized_fib(30)` | `832040` |
| **EX-26** | Sequences | Beginner | List Flattening | `flatten([[1, 2], [3, 4]])` | `[1, 2, 3, 4]` |
| **EX-27** | Sequences | Intermediate | Chunk List | `chunk_list([1, 2, 3, 4, 5], 2)` | `[[1, 2], [3, 4], [5]]` |
| **EX-28** | Sequences | Intermediate | Running Cumulative Sum | `cumulative_sum([1, 2, 3, 4])` | `[1, 3, 6, 10]` |
| **EX-29** | Sequences | Intermediate | Second Largest Number | `second_largest([10, 20, 4, 45, 99, 99])` | `45` |
| **EX-30** | Sequences | Intermediate | List Intersection | `list_intersection([1, 2, 3], [2, 3, 4])` | `[2, 3]` |
| **EX-31** | Dicts & Sets | Beginner | Word Frequency Counter | `word_frequency('test of test')` | `{'test': 2, 'of': 1}` |
| **EX-32** | Dicts & Sets | Intermediate | Dictionary Deep Merge | `merge_sum_dicts({'a': 5}, {'a': 10, 'b': 3})` | `{'a': 15, 'b': 3}` |
| **EX-33** | Dicts & Sets | Intermediate | Set Jaccard Similarity | `jaccard_similarity({1, 2, 3}, {2, 3, 4})` | `0.5` |
| **EX-34** | Dicts & Sets | Intermediate | Filter Dict by Value Threshold | `filter_threshold({'a': 10, 'b': 3, 'c': 15}, 5)` | `{'a': 10, 'c': 15}` |
| **EX-35** | Dicts & Sets | Advanced | Group By Key Selector | `group_by(['ant', 'bear', 'ape'], lambda s: s[0])` | `{'a': ['ant', 'ape'], 'b': ['bear']}` |
| **EX-36** | OOP | Beginner | Bank Account Class | `acc.deposit(100); acc.withdraw(30)` | `Balance: 70` |
| **EX-37** | OOP | Intermediate | Rectangle Geometric Area & Perimeter | `rect.area(); rect.perimeter()` | `Area: 20, Perim: 18` |
| **EX-38** | OOP | Intermediate | Inheritance Hierarchy | `dev.calculate_compensation()` | `Base + Bonus` |
| **EX-39** | OOP | Intermediate | Stack Data Structure | `stack.push(1); stack.pop()` | `1` |
| **EX-40** | OOP | Advanced | Queue Data Structure | `queue.enqueue(1); queue.dequeue()` | `1` |
| **EX-41** | File & Text | Beginner | Line Counter Simulation | `count_buffer_lines('a\nb\nc')` | `3` |
| **EX-42** | File & Text | Intermediate | CSV Row Dictionary Parser | `parse_csv_string('id,v\n1,10')` | `[{'id': '1', 'v': '10'}]` |
| **EX-43** | File & Text | Intermediate | JSON Key Extractor | `extract_json_key('{"user": {"id": 5}}', 'user.id')` | `5` |
| **EX-44** | File & Text | Intermediate | Word Wrap Formatter | `wrap_text('hello world python', 11)` | `'hello world\npython'` |
| **EX-45** | File & Text | Advanced | Log Line Severity Filter | `filter_log_severity(['[INFO] ok', '[ERROR] fail'])` | `['[ERROR] fail']` |
| **EX-46** | Data & Automation | Beginner | Mean and Median | `mean_and_median([1, 2, 3, 4, 100])` | `(22.0, 3)` |
| **EX-47** | Data & Automation | Intermediate | Min-Max Normalization | `normalize_vector([10, 20, 30])` | `[0.0, 0.5, 1.0]` |
| **EX-48** | Data & Automation | Intermediate | Euclidean Distance 2D | `euclidean_dist((0, 0), (3, 4))` | `5.0` |
| **EX-49** | Data & Automation | Intermediate | File Extension Categorizer | `categorize_ext('report.pdf')` | `'document'` |
| **EX-50** | Data & Automation | Advanced | Dry-Run Operation Logger | `plan_dry_run(['f1.txt', 'f2.png'])` | `Manifest dict` |

---

## 💻 Running the Solutions

All 50 exercises have verified solutions implemented in [`solutions.py`](./solutions.py) and are covered by our automated unit test suite:
```bash
python solutions.py
```
Or run the full test suite from the repository root:
```bash
python tests/test_all_components.py
```
