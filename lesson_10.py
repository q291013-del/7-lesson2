
# OOP tamoyillari
# 1) vorislik (inheretence)
# 2) Polimorphism
# 3) Encapsulation
# 4) Abstaction

# -----------------------------------------

# class Father:
#     def __init__(self, last_name, address):
#         self.last_name = last_name
#         self.address = address
#
#     def get_data(self):
#         return f"{self.last_name}ning manzili {self.address}"
#
#
# class Son(Father):
#     def __init__(self, last_name, address, first_name):
#         super().__init__(last_name, address)
#         self.first_name = first_name
#
#
# son = Son(last_name="Agzamov", address="Toshkent", first_name="Ismoil")
# print(son.last_name)
# print(son.first_name)
# print(son.get_data())

# -----------------------------------------


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def speak(self):
#         return "Hamma hayvonlar gapiradi"
#
#
# class Dog(Animal):
#     def __init__(self, name, age, color):
#         super().__init__(name, age)
#         self.color = color
#
#     def speak(self):
#         return "Kuchuk vov deydi"
#
#
# class Cat(Animal):
#
#     def __init__(self, name, age, weight):
#         super().__init__(name, age)
#         self.weight = weight
#
#     def speak(self):
#         return "Myav deydi"


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return "Man Doxtir bolib ishliman"

class Policeman(Person):

    def __init__(self, name, age, address):
        super().__init__(name, age)
        self.address = address

    def speak(self):
            return "Man Policiada ishliman"

class Doctor(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.name = name
        self.age = age

    def speak(self):
        return "Man Doxtir bolib ishliman"
policeman = Policeman(name="Xikmatulla", age=35, address="qora-qamish 2/1")
print(policeman.name, policeman.age, policeman.address)
print(policeman.speak())