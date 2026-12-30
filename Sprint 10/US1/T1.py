class Car:
    def __init__(self, name, year):
        self.name = name
        self.year = year

    def describe(self):
        return f"{self.name} bouwjaar ({self.year})"

    def sound(self):
        return "Toet!"


class Bike:
    def __init__(self, name, year):
        self.name = name
        self.year = year

    def describe(self):
        return f"{self.name} ({self.year})"

    def sound(self):
        return "Ring!"



car = Car("Golf", 2019)
bike = Bike("Gazelle", 2021)

print(car.describe())
print(car.sound())
print(bike.describe())
print(bike.sound())



# Gelijke regels in Car en Bike:
# -     self.name = name
# -     self.year = year
# - def describe(self):
# -     return f"{self.name} ({self.year})"