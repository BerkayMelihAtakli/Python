MAX_ENTRIES = 3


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


class Scoreboard:
    def __init__(self):
        self.__entries = []

    def add(self, entry):
        self.__entries.append(entry)
        self.__entries.sort(reverse=True)
        del self.__entries[MAX_ENTRIES:]

    def top(self, n):
        return self.__entries[:n]


board = Scoreboard()
board.add(HighScore("Mia", 30))
board.add(HighScore("Tom", 50))
board.add(HighScore("Eva", 20))
board.add(HighScore("Sam", 40))
board.add(HighScore("Lou", 10))
board.add(HighScore("Zed", 99))

print(board.top(3))
print(board.top(2))

best = board.top(3)
best.clear()
print(board.top(3))

try:
    print(board.__entries)
except AttributeError:
    print("AttributeError: __entries is niet direct bereikbaar")