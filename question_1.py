# Base class
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start_engine(self):
        return f"{self.brand} vehicle engine starting..."


# Car Subclass
class Car(Vehicle):
    def start_engine(self):
        return f"{self.brand} car engine roars to life with a key or button start."


# Bike Subclass
class Bike(Vehicle):
    def start_engine(self):
        return f"{self.brand} bike engine starts with a kick or self-start button."


# Implementation
v = Vehicle("Generic")
c = Car("Toyota")
b = Bike("BMW")

print(v.start_engine())  # Output: Generic vehicle engine starting...
print(c.start_engine())  # Output: Toyota car engine roars to life with a key or button start.
print(b.start_engine())  # Output: BMW bike engine starts with a kick or self-start button.
