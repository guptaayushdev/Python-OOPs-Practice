class Car():
    def __init__(self):
        self.__brand = input("Enter the brand of the car: ")
        self.model = input("Enter the model of the car: ")

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.model}"

    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod
    def description():
        return "Car Hurre"

class ElectricCar(Car):
    def __init__(self):
        super().__init__()
        self.battery_capacity = input("Enter the battery capacity of the electric car: ")

    def fuel_type(self):
        return "Electric Charge"

# my_car = Car()
# print(my_car.brand)
# print(my_car.model)
# print(my_car.full_name())

my_car2 = Car()
# print(my_car2.brand)
# print(my_car2.model)
# print(my_car2.full_name())
print(my_car2.description())

# my_electric_car = ElectricCar()
# print(my_electric_car.get_brand())
# print(my_electric_car.model)
# print(my_electric_car.battery_capacity)
# print(my_electric_car.fuel_type())
