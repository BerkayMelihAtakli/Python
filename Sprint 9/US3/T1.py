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



board = []
board.append(HighScore("Mia", 30))
board.append(HighScore("Tom", 50))
board.append(HighScore("Eva", 20))
board.append(HighScore("Sam", 40))
board.append(HighScore("Lou", 10))

print(board)

board.append(HighScore("Zed", 99))
print(board[0])

best = board
best.clear()

print(board)



# Niemand bewaakt de regels van het scorebord, omdat de regels (sorteren met de hoogste score vooraan en maximaal 3 scores bewaren) nergens zijn vastgelegd.