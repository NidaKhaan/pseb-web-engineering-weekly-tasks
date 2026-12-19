
# Vehicle Inheritance Activity

# Parent class
class Vehicle:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(f"{self.brand} vehicle has started.")

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Color: {self.color}")


# Child class 1
class Bike(Vehicle):

    def start(self):
        print(f"{self.brand} bike has started with a kick.")


# Child class 2
class Car(Vehicle):

    def start(self):
        print(f"{self.brand} car has started with a key.")


# Creating objects
bike1 = Bike("Honda", "Red")
car1 = Car("Toyota", "Black")

# Display bike information
print("----- BIKE DETAILS -----")
bike1.display_info()
bike1.start()

# Display car information
print("\n----- CAR DETAILS -----")
car1.display_info()
car1.start()
