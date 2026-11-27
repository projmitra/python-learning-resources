"""
ProjMitra Python Learning Resources — Master Automated QA Suite
Validates:
1. 10 Core Educational Modules
2. 10 Standalone Mini-Projects
3. 4 Optional Industry-Standard Library Modules
4. 50 Practice Exercise Solutions
"""
import unittest
import importlib.util
import os
import sys

BASE_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def load_module_from_path(module_name: str, file_path: str):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {file_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class TestCoreEducationalModules(unittest.TestCase):
    def test_01_fundamentals(self):
        mod = load_module_from_path("m01", os.path.join(BASE_PATH, "01-python-fundamentals", "examples.py"))
        res = mod.demonstrate_fundamentals()
        self.assertEqual(res["student"], "Aarav Sharma")
        self.assertEqual(res["score"], 93)

    def test_02_control_flow(self):
        mod = load_module_from_path("m02", os.path.join(BASE_PATH, "02-control-flow", "examples.py"))
        res = mod.evaluate_performance([95, 80, 45, 30])
        self.assertEqual(res["distinctions"], 2)
        self.assertEqual(res["remedials"], 1)

    def test_03_functions(self):
        mod = load_module_from_path("m03", os.path.join(BASE_PATH, "03-functions-and-modules", "examples.py"))
        self.assertEqual(mod.apply_discount(100.0, 10.0), 90.0)
        self.assertEqual(mod.apply_discount(500.0, 20.0), 400.0)

    def test_04_data_structures(self):
        mod = load_module_from_path("m04", os.path.join(BASE_PATH, "04-data-structures", "examples.py"))
        records = [
            {"name": "Alice", "domain": "AI", "score": 90},
            {"name": "Bob", "domain": "ML", "score": 80}
        ]
        res = mod.process_student_enrolments(records)
        self.assertEqual(res["unique_domains"], ["AI", "ML"])
        self.assertEqual(res["high_performers"], ["Alice"])

    def test_05_oop(self):
        mod = load_module_from_path("m05", os.path.join(BASE_PATH, "05-object-oriented-programming", "examples.py"))
        meta = mod.ProjectMetadata("p1", "Test Project", "AI", 500.0)
        cap = mod.CapstonePackage(meta, "Author", 20)
        cap.verify_submission()
        self.assertEqual(cap.calculate_final_price(10.0), 450.0)

    def test_06_file_handling(self):
        mod = load_module_from_path("m06", os.path.join(BASE_PATH, "06-file-handling", "examples.py"))
        csv_out = mod.generate_csv_report([{"a": 1, "b": 2}])
        self.assertIn("a,b", csv_out)
        parsed = mod.parse_json_safely('{"status": "ok"}')
        self.assertEqual(parsed.get("status"), "ok")

    def test_07_error_handling(self):
        mod = load_module_from_path("m07", os.path.join(BASE_PATH, "07-error-handling", "examples.py"))
        valid = mod.safe_process_record({"id": "1", "email": "a@b.com", "semester": 5})
        self.assertEqual(valid["status"], "success")
        invalid = mod.safe_process_record({"id": "1", "email": "bad", "semester": 5})
        self.assertEqual(invalid["status"], "validation_failure")

    def test_08_data_analysis(self):
        mod = load_module_from_path("m08", os.path.join(BASE_PATH, "08-python-for-data-analysis", "examples.py"))
        stats = mod.calculate_column_statistics([10.0, 20.0, 30.0])
        self.assertEqual(stats["count"], 3)
        self.assertEqual(stats["mean"], 20.0)

    def test_09_machine_learning(self):
        mod = load_module_from_path("m09", os.path.join(BASE_PATH, "09-python-for-machine-learning", "examples.py"))
        metrics = mod.compute_classification_metrics([1, 0, 1], [1, 0, 1])
        self.assertEqual(metrics["accuracy"], 1.0)
        self.assertEqual(metrics["f1_score"], 1.0)

    def test_10_automation(self):
        mod = load_module_from_path("m10", os.path.join(BASE_PATH, "10-python-for-automation", "examples.py"))
        plan = mod.plan_file_categorization(["doc.pdf", "code.py"])
        res = mod.execute_automation_plan(plan, dry_run=True)
        self.assertEqual(res["total_operations"], 2)
        self.assertTrue(res["dry_run"])

class TestMiniProjects(unittest.TestCase):
    def test_p01_calculator(self):
        mod = load_module_from_path("p01", os.path.join(BASE_PATH, "mini-projects", "01-calculator", "main.py"))
        self.assertEqual(mod.calculate("+", 10, 5), 15)
        self.assertEqual(mod.calculate("*", 4, 3), 12)
        with self.assertRaises(ZeroDivisionError):
            mod.calculate("/", 10, 0)

    def test_p02_guessing_game(self):
        mod = load_module_from_path("p02", os.path.join(BASE_PATH, "mini-projects", "02-number-guessing-game", "main.py"))
        game = mod.GuessingGame(target=50, max_attempts=3)
        self.assertEqual(game.submit_guess(25)["status"], "continue")
        self.assertEqual(game.submit_guess(50)["status"], "won")

    def test_p03_expense_tracker(self):
        mod = load_module_from_path("p03", os.path.join(BASE_PATH, "mini-projects", "03-expense-tracker", "main.py"))
        tracker = mod.ExpenseTracker()
        tracker.add_expense("1", "Books", "Education", 500.0)
        tracker.add_expense("2", "Food", "Living", 250.0)
        self.assertEqual(tracker.get_total(), 750.0)

    def test_p04_todo_manager(self):
        mod = load_module_from_path("p04", os.path.join(BASE_PATH, "mini-projects", "04-todo-list-manager", "main.py"))
        tm = mod.TaskManager()
        t = tm.create_task("Study", "High")
        self.assertEqual(len(tm.list_pending()), 1)
        tm.complete_task(t.task_id)
        self.assertEqual(len(tm.list_pending()), 0)

    def test_p05_quiz_engine(self):
        mod = load_module_from_path("p05", os.path.join(BASE_PATH, "mini-projects", "05-quiz-application", "main.py"))
        quiz = mod.QuizEngine()
        res = quiz.evaluate({1: "B", 2: "C", 3: "B"})
        self.assertEqual(res["score"], 3)
        self.assertEqual(res["percentage"], 100.0)

    def test_p06_contact_book(self):
        mod = load_module_from_path("p06", os.path.join(BASE_PATH, "mini-projects", "06-contact-book", "main.py"))
        cb = mod.ContactBook()
        cb.add_contact("Rohan Sharma", "9876543210", "rohan@college.edu")
        self.assertEqual(len(cb.search("rohan")), 1)

    def test_p07_csv_analyzer(self):
        mod = load_module_from_path("p07", os.path.join(BASE_PATH, "mini-projects", "07-csv-data-analyzer", "main.py"))
        csv_text = "id,val\n1,10\n2,20\n3,30"
        res = mod.TabularAnalyzer.analyze_numeric_column(csv_text, "val")
        self.assertEqual(res["mean"], 20.0)
        self.assertEqual(res["count"], 3)

    def test_p08_file_organizer(self):
        mod = load_module_from_path("p08", os.path.join(BASE_PATH, "mini-projects", "08-file-organizer", "main.py"))
        org = mod.FileOrganizer()
        plan = org.plan_organization(["paper.pdf", "script.py"])
        self.assertEqual(plan[0]["destination_folder"], "documents")
        self.assertEqual(plan[1]["destination_folder"], "code")

    def test_p09_metrics_dashboard(self):
        mod = load_module_from_path("p09", os.path.join(BASE_PATH, "mini-projects", "09-data-visualization-dashboard", "main.py"))
        dist = mod.MetricsDashboard.generate_ascii_distribution([12, 15, 25])
        self.assertTrue(len(dist) >= 2)

    def test_p10_ml_classifier(self):
        mod = load_module_from_path("p10", os.path.join(BASE_PATH, "mini-projects", "10-machine-learning-demo", "main.py"))
        clf = mod.NearestCentroidClassifier()
        clf.fit([[1.0, 1.0], [9.0, 9.0]], [0, 1])
        preds = clf.predict([[1.1, 1.0], [8.9, 9.1]])
        self.assertEqual(preds, [0, 1])

class TestOptionalLibraries(unittest.TestCase):
    def test_opt_01_numpy(self):
        mod = load_module_from_path("opt_numpy", os.path.join(BASE_PATH, "optional-libraries", "01-numpy", "examples.py"))
        res = mod.demonstrate_numpy_operations()
        self.assertEqual(res["shape_2d"], [2, 3])
        self.assertEqual(res["dot_product_shape"], [2, 1])

    def test_opt_02_pandas(self):
        mod = load_module_from_path("opt_pandas", os.path.join(BASE_PATH, "optional-libraries", "02-pandas", "examples.py"))
        res = mod.demonstrate_pandas_pipeline()
        self.assertEqual(res["total_records"], 6)
        self.assertEqual(res["high_scorer_count"], 4)

    def test_opt_03_matplotlib(self):
        mod = load_module_from_path("opt_mpl", os.path.join(BASE_PATH, "optional-libraries", "03-matplotlib", "examples.py"))
        test_out = os.path.join(BASE_PATH, "tests", "temp_test_chart.png")
        saved = mod.generate_sample_figure(test_out)
        self.assertTrue(os.path.exists(saved))
        self.assertGreater(os.path.getsize(saved), 1000)
        if os.path.exists(saved):
            os.remove(saved)

    def test_opt_04_scikit_learn(self):
        mod = load_module_from_path("opt_sklearn", os.path.join(BASE_PATH, "optional-libraries", "04-scikit-learn", "examples.py"))
        res = mod.demonstrate_sklearn_pipeline()
        self.assertEqual(res["samples_trained"], 150)
        self.assertEqual(res["samples_tested"], 50)
        self.assertGreater(res["accuracy"], 0.70)

class TestExerciseSolutions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sol = load_module_from_path("solutions", os.path.join(BASE_PATH, "exercises", "solutions.py"))

    def test_ex01_safe_sum(self):
        self.assertEqual(self.sol.safe_sum(10, 20), 30.0)
        with self.assertRaises(TypeError):
            self.sol.safe_sum("a", 1)

    def test_ex02_temp(self):
        self.assertEqual(self.sol.celsius_to_fahrenheit(0), 32.0)
        self.assertEqual(self.sol.celsius_to_fahrenheit(100), 212.0)

    def test_ex03_reverse(self):
        self.assertEqual(self.sol.reverse_string("hello"), "olleh")

    def test_ex04_vowels(self):
        self.assertEqual(self.sol.count_vowels("Apple"), 2)

    def test_ex05_interest(self):
        self.assertEqual(self.sol.simple_interest(1000, 5, 2), 100.0)

    def test_ex06_even(self):
        self.assertTrue(self.sol.is_even(42))
        self.assertFalse(self.sol.is_even(7))

    def test_ex07_clamp(self):
        self.assertEqual(self.sol.clamp(15, 0, 10), 10)
        self.assertEqual(self.sol.clamp(-5, 0, 10), 0)

    def test_ex08_bitwise_odd(self):
        self.assertTrue(self.sol.bitwise_is_odd(9))
        self.assertFalse(self.sol.bitwise_is_odd(8))

    def test_ex09_compound_interest(self):
        self.assertEqual(self.sol.compound_interest(1000, 0.05, 1, 2), 1102.5)

    def test_ex10_safe_int(self):
        self.assertEqual(self.sol.safe_int("123"), 123)
        self.assertEqual(self.sol.safe_int("abc", -1), -1)

    def test_ex11_leap_year(self):
        self.assertTrue(self.sol.is_leap_year(2024))
        self.assertFalse(self.sol.is_leap_year(2023))

    def test_ex12_letter_grade(self):
        self.assertEqual(self.sol.letter_grade(95), "A")
        self.assertEqual(self.sol.letter_grade(55), "F")

    def test_ex13_quadrant(self):
        self.assertEqual(self.sol.find_quadrant(2, 3), 1)
        self.assertEqual(self.sol.find_quadrant(-2, -3), 3)

    def test_ex14_triangle(self):
        self.assertTrue(self.sol.is_valid_triangle(3, 4, 5))
        self.assertFalse(self.sol.is_valid_triangle(1, 2, 10))

    def test_ex15_bmi(self):
        self.assertEqual(self.sol.classify_bmi(70, 1.75), "Normal")

    def test_ex16_factorial(self):
        self.assertEqual(self.sol.factorial(5), 120)

    def test_ex17_fibonacci(self):
        self.assertEqual(self.sol.fibonacci(5), [0, 1, 1, 2, 3])

    def test_ex18_prime(self):
        self.assertTrue(self.sol.is_prime(29))
        self.assertFalse(self.sol.is_prime(30))

    def test_ex19_collatz(self):
        self.assertEqual(self.sol.collatz_steps(6), 8)

    def test_ex20_multiplication(self):
        self.assertEqual(self.sol.multiplication_table(4, 3), [4, 8, 12])

    def test_ex21_var_mean(self):
        self.assertEqual(self.sol.variable_mean(10, 20, 30), 20.0)

    def test_ex22_palindrome(self):
        self.assertTrue(self.sol.is_palindrome("Madam, in Eden, I'm Adam"))

    def test_ex23_invert_dict(self):
        inv = self.sol.invert_dict({"a": 1, "b": 1})
        self.assertEqual(inv[1], ["a", "b"])

    def test_ex24_dedup(self):
        self.assertEqual(self.sol.deduplicate_ordered([1, 2, 2, 3, 1]), [1, 2, 3])

    def test_ex25_memo_fib(self):
        self.assertEqual(self.sol.memoized_fib(10), 55)

    def test_ex26_flatten(self):
        self.assertEqual(self.sol.flatten([[1], [2, 3]]), [1, 2, 3])

    def test_ex27_chunk(self):
        self.assertEqual(self.sol.chunk_list([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_ex28_cumsum(self):
        self.assertEqual(self.sol.cumulative_sum([1, 2, 3]), [1, 3, 6])

    def test_ex29_second_largest(self):
        self.assertEqual(self.sol.second_largest([10, 30, 20]), 20)

    def test_ex30_intersection(self):
        self.assertEqual(self.sol.list_intersection([1, 2, 3], [2, 3, 4]), [2, 3])

    def test_ex31_word_freq(self):
        self.assertEqual(self.sol.word_frequency("a b a")["a"], 2)

    def test_ex32_merge_sum(self):
        m = self.sol.merge_sum_dicts({"a": 2}, {"a": 3, "b": 4})
        self.assertEqual(m["a"], 5)

    def test_ex33_jaccard(self):
        self.assertEqual(self.sol.jaccard_similarity({1, 2}, {2, 3}), round(1/3, 4))

    def test_ex34_threshold(self):
        self.assertEqual(self.sol.filter_threshold({"a": 5, "b": 15}, 10), {"b": 15})

    def test_ex35_group_by(self):
        g = self.sol.group_by(["cat", "car", "dog"], lambda s: s[0])
        self.assertEqual(len(g["c"]), 2)

    def test_ex36_bank_account(self):
        acc = self.sol.BankAccount(100)
        acc.deposit(50)
        acc.withdraw(30)
        self.assertEqual(acc.balance, 120)

    def test_ex37_rectangle(self):
        r = self.sol.Rectangle(4, 5)
        self.assertEqual(r.area(), 20)
        self.assertEqual(r.perimeter(), 18)

    def test_ex38_employee_dev(self):
        dev = self.sol.Developer("Ravi", 80000, 15000)
        self.assertEqual(dev.total_compensation(), 95000)

    def test_ex39_stack(self):
        s = self.sol.Stack()
        s.push(10)
        s.push(20)
        self.assertEqual(s.pop(), 20)
        self.assertEqual(s.peek(), 10)

    def test_ex40_queue(self):
        q = self.sol.Queue()
        q.enqueue(10)
        q.enqueue(20)
        self.assertEqual(q.dequeue(), 10)

    def test_ex41_lines(self):
        self.assertEqual(self.sol.count_buffer_lines("a\nb\nc"), 3)

    def test_ex42_csv_parser(self):
        rows = self.sol.parse_csv_string("id,val\n1,10")
        self.assertEqual(rows[0]["id"], "1")

    def test_ex43_json_extractor(self):
        val = self.sol.extract_json_key('{"a": {"b": 42}}', "a.b")
        self.assertEqual(val, 42)

    def test_ex44_wrap_text(self):
        wrapped = self.sol.wrap_text("hello world python", 11)
        self.assertIn("\n", wrapped)

    def test_ex45_log_filter(self):
        logs = ["[INFO] start", "[ERROR] fail", "[WARNING] slow"]
        filtered = self.sol.filter_log_severity(logs)
        self.assertEqual(len(filtered), 2)

    def test_ex46_mean_median(self):
        self.assertEqual(self.sol.mean_and_median([1, 2, 3, 4, 5]), (3.0, 3))

    def test_ex47_normalize_vector(self):
        self.assertEqual(self.sol.normalize_vector([0, 5, 10]), [0.0, 0.5, 1.0])

    def test_ex48_euclidean(self):
        self.assertEqual(self.sol.euclidean_dist((0, 0), (3, 4)), 5.0)

    def test_ex49_categorize_ext(self):
        self.assertEqual(self.sol.categorize_ext("notes.pdf"), "document")
        self.assertEqual(self.sol.categorize_ext("model.py"), "code")

    def test_ex50_dry_run_plan(self):
        plan = self.sol.plan_dry_run(["doc.pdf", "code.py"])
        self.assertTrue(plan["dry_run"])
        self.assertEqual(len(plan["planned_actions"]), 2)

if __name__ == "__main__":
    unittest.main()
