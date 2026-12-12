#Basic syntax of oops with a e.g. of car class with 2 attribute

class Car:     #self : ek neya key word hai jo ki same js ke this jasa hai matlab ye bata hai ki us hi class ki attribute hai
    total_car = 0   #class variable can be access without obj
    def __init__(self, brand, model):     #__init__ ye constructor hai
        self.__brand = brand   # 2 _ before attribute name makes it private
        self.__model = model
        Car.total_car += 1

    def fullName(self):
        return f"{self.__brand}{self.__model}"


    # Encapsulation
    def get_brand(self):
        return self.__brand + "I`m inside the getter function" 


    #Static method
    @staticmethod     #decorator for static method
    def car_genral_info():
        return "Cars are mode of transport"

    #property decorrator
    @property
    def model (self):
        return self.__model

# Inheritance

class ElectricCar(Car):
    def __init__(self, __brand,model,battry_size):
        super().__init__(__brand,model)     # super keyword used to inherit from parent class
        self.battry_size = battry_size


my_electric_car = ElectricCar("Tesla","Model S", "85kWh")

#print(isinstance(my_electric_car,Car))

# print(my_electric_car.battry_size)
#print(my_electric_car.fullName())



my_car = Car("Pagani","Zonda 7000")
#my_car.model = "G-wagon"
#print(my_car.model)
# print(my_car.get_brand())

#print(f"Car brand: {my_car.brand} and model: {my_car.model}")
#print(my_car.fullName())


# print(Car.total_car)

#print(Car.car_genral_info())

#Multiple inheritance
class Battery:
    def battery_info(self):
        return "Battery check"

class Engin:
    def engin_info(self):
        return "Engin check"

class Electric_Car2(Battery,Engin,Car):
    pass


my_new_ev = Electric_Car2("Tata","Ev")

print(my_new_ev.battery_info())
print(my_new_ev.engin_info())