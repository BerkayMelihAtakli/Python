class Vehicle:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return "..."

    def move(self):
        return "beweegt"

    def describe(self):
        return f"{self.name} {self.move()}"


class Car(Vehicle):
    def sound(self):
        return "Toet!"

    def move(self):
        return "rijdt"


class Bike(Vehicle):
    def sound(self):
        return "Ring!"

    def move(self):
        return "fietst"


class Boat(Vehicle):
    def sound(self):
        return "Toeter!"

    def move(self):
        return "vaart"

    def describe(self):
        return super().describe() + " en laat de toeter klinken"


class Scooter(Vehicle):
    def move(self):
        return "zoeft"


vehicles = [
    Car("Golf"),
    Bike("Gazelle"),
    Boat("Zeemeeuw"),
    Scooter("Vespa"),
]

for v in vehicles:
    print(v.name, v.sound(), v.describe())
