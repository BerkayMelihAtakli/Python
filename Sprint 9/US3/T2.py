class HighScore:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"{self.name}: {self.score}"

    def __repr__(self):
        return f"HighScore('{self.name}', {self.score})"

    def __eq__(self, other):
        if not isinstance(other, HighScore):
            return NotImplemented
        return self.name == other.name and self.score == other.score

    def __lt__(self, other):
        if not isinstance(other, HighScore):
            return NotImplemented
        return self.score < other.score
