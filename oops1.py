# class parent:
#     def house(self):
#         print("parent has a house")
# class child(parent):
#     def bike(self):
#         print("child has a bike")
# obj = child()
# obj.house()
# obj.bike()


# single inheritance
# class A:
#     def show(self):
#         print("Parent")
# class B(A):
#     pass

# obj = B()
# obj.show()


# multiple inheritance
# class Father:
#     def father(self):
#         print("Father")
# class Mother:
#     def mother(self):
#         print("Mother")
# class Child(Father, Mother):
#     pass

# obj = Child()
# obj.father()
# obj.mother()


# # multilevel inheritance
# class A:
#     def show(self):
#         print("A")
# class B(A):
#     pass
# class C(B):
#     pass

# obj = C()
# obj.show()


# # hierachical inheritance
# class Father:
#     def house(self):
#         print("House")
# class Son(Father):
#     pass
# class Daughter(Father):
#     pass

# obj = Son()
# obj.house()

# obj2 = Daughter()
# obj2.house()



# encapsulation
# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance
#     def deposit(self,amount):
#         self.__balance += amount
#         print("deposited:",amount)
#     def withdraw(self,amount):
#             if amount <= self.__balance:
#                self.__balance -= amount
#                print("withdraw:",amount)
#             else:
#                  print("insufficient balance")
#     def display(self):
#          print("balance:",self.__balance) 
# obj = BankAccount(5000)
# obj.deposit(2000)
# obj.withdraw(1000)
# obj.display()                        
        
# method overiding
# class Animal:
#     def sound(self):
#         print("animal makes a sound")
# class dog:
#     def sound(self):
#         print("dogs barks")
# class cat:
#     def sound(self):
#         print("cat meow")
# obj1 = dog()
# obj2 = cat()
# obj1.sound()
# obj2.sound()     


# method overloading
# class calculator:
#     def add(self,a,b=0,c=0):
#         print(a+b+c)
# obj = calculator()
# obj.add(10,20)
# obj.add(10,20,30)
# obj.add(10)

# operator overloading
# a = 10
# b = 20
# print(a + b)
# x = "hello"
# y = "python"
# print(x + y)
        
# getter and setter method
# class student:
#     def __init__(self):
#         self.__marks = 0
#     def get_marks(self):
#         return self.__marks
#     def set_marks(self,marks):
#          self.__marks = marks
# obj = student()
# obj.set_marks(95)
# print("student marks:",obj.get_marks())         

# Simple Interest and Compound Interest
# class Interest:
#     def calculate(self):
#         pass
# class SimpleInterest(Interest):
#     def calculate(self):
#         p = 10000
#         r = 5
#         t = 2
#         print("Simple Interest:", (p * r * t) / 100)
# class CompoundInterest(Interest):
#     def calculate(self):
#         p = 10000
#         r = 5
#         t = 2
#         print("Compound Interest:", p * (1 + r/100) ** t - p)
# obj1 = SimpleInterest()
# obj2 = CompoundInterest()
# obj1.calculate()
# obj2.calculate()

# Speed calculation using polymorphism
# class Vehicle:
#     def speed(self):
#         pass
# class Car(Vehicle):
#     def speed(self):
#         print("Car Speed:", 200/4)
# class Bike(Vehicle):
#     def speed(self):
#         print("Bike Speed:", 100/2)
# obj1 = Car()
# obj2 = Bike()
# obj1.speed()
# obj2.speed()

# Temperature Conversion
# class Temperature:
#     def __init__(self, celsius):
#         self.__celsius = celsius
#     def fahrenheit(self):
#         return (self.__celsius * 9/5) + 32
# obj = Temperature(30)
# print("Fahrenheit:", obj.fahrenheit())

# Student Percentage
class Student:
    def __init__(self, marks, total):
        self.__marks = marks
        self.__total = total
    def percentage(self):
        return (self.__marks / self.__total) * 100
obj = Student(450, 500)
print("Percentage:", obj.percentage())

# Circle – Area and Circumference
class Circle:
    def __init__(self, radius):
        self.__radius = radius
    def area(self):
        return 3.14 * self.__radius * self.__radius
    def circumference(self):
        return 2 * 3.14 * self.__radius
obj = Circle(5)
print("Area:", obj.area())
print("Circumference:", obj.circumference())


# Square – Area and Perimeter
class Square:
    def __init__(self, side):
        self.__side = side
    def area(self):
        return self.__side ** 2
    def perimeter(self):
        return 4 * self.__side
obj = Square(6)
print("Area:", obj.area())
print("Perimeter:", obj.perimeter())