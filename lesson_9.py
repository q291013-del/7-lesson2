# indexlanmagan
# car = [
#     {"model": "Matiz",
#      "price": 3_000,
#      "year": 1999},
#     {"model": "Nexia",
#      "price": 6_000,
#      "year": 2002},
#     {"model": "Damas",
#      "price": 5_000,
#      "year": 2005},
# ]

# print(car['model'])
# print(car[1]['price'])
# print(f"{car[0]['model']}ning narxi {car[0]['price']}")

# ------------------------------------------------

# OOP

# class Car:
#     def __init__(self, model, price, year):
#         self.model = model
#         self.price = price
#         self.year = year

# obyekt olish
# car = Car(model="Damas", price=4_000, year=2005)
# car2 = Car(model="Nexia", price=4_000, year=2005)
# car3 = Car(model="Gentra", price=4_000, year=2005)
# car4 = Car(model="Damas", price=4_000, year=2005)
# cars = [car, car2, car3, car4]
# print(car.model)
# print(car.price)
# print(f"{car4.model}ning narxi {car4.price}")
# for c in cars:
#     print(f"{c.model}ning narxi {c.price}")


# class Student:
#     def __init__(self, name, age, address):
#         self.name = name
#         self.age = age
#         self.address = address
# std = Student(name="Samandar", age=19, address="Chorsu eski shaxar")
# std2 = Student(name="Ali", age=17, address="Sagban")
# std3 = Student(name="Ismoil", age=23, address="Sergili")
# print(std.name, std.age, std.address)
# print(std2.name, std2.age, std2.address)
# print(std3.name, std3.age, std3.address)
# sd

class Car:
    def __init__(self, model, price, year):
        self.model = model
        self.price = price
        self.year = year

    # method
    def get_address(self):
        return f"{self.model} ismi {self.price} yoshi, ozi uy yoq+uu {self.year}"

car=Car(model="Jalil", price=13, year="loli")
print(car.get_address())