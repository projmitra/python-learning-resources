"""
Mini-Project 02: Number Guessing Game Logic
Implements deterministic evaluation of user guesses against a target number.
"""

class GuessingGame:
    def __init__(self, target: int, max_attempts: int = 7):
        self.target = target
        self.max_attempts = max_attempts
        self.attempts_used = 0
        self.is_over = False

    def submit_guess(self, guess: int) -> dict:
        if self.is_over:
            return {"status": "game_over", "message": "Game already concluded."}
        
        self.attempts_used += 1
        remaining = self.max_attempts - self.attempts_used
        
        if guess == self.target:
            self.is_over = True
            return {"status": "won", "message": "Correct guess!", "attempts": self.attempts_used}
        
        if self.attempts_used >= self.max_attempts:
            self.is_over = True
            return {"status": "lost", "message": f"Out of attempts. Target was {self.target}."}
        
        clue = "Too low" if guess < self.target else "Too high"
        return {"status": "continue", "clue": clue, "remaining": remaining}

if __name__ == "__main__":
    game = GuessingGame(target=42, max_attempts=5)
    print("Guess 20:", game.submit_guess(20))
    print("Guess 50:", game.submit_guess(50))
    print("Guess 42:", game.submit_guess(42))
