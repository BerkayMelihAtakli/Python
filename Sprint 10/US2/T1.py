class Vehicle:
    def __init__(self, name, kind):
        self.name = name
        self.kind = kind

    def sound(self):
        if self.kind == "car":
            return "Toet!"
        elif self.kind == "bike":
            return "Ring!"
        elif self.kind == "boat":
            return "Toeter!"
        else:
            return "..."

    def move(self):
        if self.kind == "car":
            return "rijdt"
        elif self.kind == "bike":
            return "fietst"
        elif self.kind == "boat":
            return "vaart"
        else:
            return "beweegt"


vehicles = [
    Vehicle("Golf", "car"),
    Vehicle("Gazelle", "bike"),
    Vehicle("Zeemeeuw", "boat"),
    Vehicle("Vespa", "scooter"),
    Vehicle("Bolide", "Car"),
]

for v in vehicles:
    print(v.name, v.sound(), v.move())


# Nieuwe soort (zoals "tram"): 2 plekken aanpassen (sound() en move()).
# "Car" geeft geen fout: het past nergens en valt gewoon in de else.

