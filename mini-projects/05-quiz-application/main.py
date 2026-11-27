"""
Mini-Project 05: Academic Quiz Engine
Evaluates student responses against a knowledge bank.
"""

class QuizEngine:
    def __init__(self):
        self.questions = [
            {
                "id": 1,
                "question": "What is the return type of the function type(42.0)?",
                "options": ["A) int", "B) float", "C) double", "D) decimal"],
                "answer": "B"
            },
            {
                "id": 2,
                "question": "Which Python collection type guarantees element uniqueness?",
                "options": ["A) list", "B) tuple", "C) set", "D) dict_values"],
                "answer": "C"
            },
            {
                "id": 3,
                "question": "Which keyword defines an anonymous inline function in Python?",
                "options": ["A) def", "B) lambda", "C) func", "D) anon"],
                "answer": "B"
            }
        ]

    def evaluate(self, user_answers: dict[int, str]) -> dict:
        score = 0
        total = len(self.questions)
        details = []

        for q in self.questions:
            user_ans = user_answers.get(q["id"], "").strip().upper()
            is_correct = (user_ans == q["answer"])
            if is_correct:
                score += 1
            details.append({"q_id": q["id"], "correct": is_correct, "expected": q["answer"]})

        percentage = round((score / total) * 100, 2)
        return {"score": score, "total": total, "percentage": percentage, "details": details}

if __name__ == "__main__":
    quiz = QuizEngine()
    test_answers = {1: "B", 2: "C", 3: "B"}
    res = quiz.evaluate(test_answers)
    print(f"Quiz Results: {res['score']}/{res['total']} ({res['percentage']}%)")
