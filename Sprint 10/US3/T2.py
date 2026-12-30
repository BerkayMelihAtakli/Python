class Vehicle:
    def __init__(self, name):
        self.name = name


class MotorVehicle(Vehicle):
    def refuel(self):
        return f"{self.name} tankt"


class Bike(Vehicle):
    pass


class Sailboat(Vehicle):
    pass


class Engine:
    def __init__(self, power):
        self.power = power


class Car(MotorVehicle):
    def __init__(self, name, power):
        super().__init__(name)
        self.engine = Engine(power)


car = Car("Golf", 110)
vehicles = [
    car,
    Bike("Gazelle"),
    Sailboat("Zeemeeuw"),
]

for vehicle in vehicles:
    if isinstance(vehicle, MotorVehicle):
        print(vehicle.refuel())
    else:
        print(f"{vehicle.name} tankt niet")

print(car.engine.power)
