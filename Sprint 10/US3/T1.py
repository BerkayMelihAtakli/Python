class Vehicle:
    def __init__(self, name):
        self.name = name

    def refuel(self):
        return f"{self.name} tankt"


class Car(Vehicle):
    pass


class Bike(Vehicle):
    pass


class Sailboat(Vehicle):
    pass


vehicles = [
    Car("Golf"),
    Bike("Gazelle"),
    Sailboat("Zeemeeuw"),
]

for v in vehicles:
    print(v.refuel())

# Bike en Sailboat kunnen niet tanken, maar het programma zegt er niets over.
# De fout zit in Vehicle: refuel() hoort niet bij alle kinderen.
