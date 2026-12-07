#Basic syntax of oops with a e.g. of car class with 2 attribute

class Car:     #self : ek neya key word hai jo ki same js ke this jasa hai matlab ye bata hai ki us hi class ki attribute hai
    def __init__(self, brand, model):     #__init__ ye constructor hai
        self.brand = brand
        self.model = model

    def fullName(self):
        return f"{self.brand}{self.model}"

# Inheritance

class ElectricCar(Car):
    def __init__(self, brand,model,battry_size):
        super().__init__(brand,model)
        self.battry_size = battry_size


my_electric_car = ElectricCar("Tesla","Model S", "85kWh")

print(my_electric_car.battry_size)
print(my_electric_car.fullName())

my_car = Car("Pagani","Zonda 7000")

# print(f"Car brand: {my_car.brand} and model: {my_car.model}")
# print(my_car.fullName())