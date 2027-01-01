class Vehicle:
    def __init__(self, name, fuel):
        self.name = name
        self.__fuel = fuel

    def get_fuel(self):
        return self.__fuel


class BrokenCar(Vehicle):
    def drive(self):
        self.__fuel -= 5
        return f"{self.name} rijdt"


golf = BrokenCar("Golf", 10)
try:
    print(golf.drive())
except AttributeError as error:
    print("Fout:", error)

polo = Vehicle("Polo", 10)
print(vars(polo))

# Python verandert __fuel in Vehicle naar _Vehicle__fuel.
# BrokenCar zoekt zelf naar _BrokenCar__fuel, en die bestaat niet.
