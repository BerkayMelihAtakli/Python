class Vehicle:
    def __init__(self, name, year):
        self.name = name
        self.year = year

    def describe(self):
        return f"{self.name}, bouwjaar {self.year}"


class Car(Vehicle):
    def __init__(self, name, year, fuel):
        super().__init__(name, year)
        self.fuel = fuel

    def sound(self):
        return "Toet!"


class Bike(Vehicle):
    def __init__(self, name, year, electric):
        super().__init__(name, year)
        self.electric = electric

    def sound(self):
        return "Ring!"


car = Car("Golf", 2019, "diesel")
bike = Bike("Gazelle", 2021, True)

print(car.describe())
print(car.sound())
print(car.fuel)

print(bike.describe())
print(bike.sound())
print(bike.electric)
