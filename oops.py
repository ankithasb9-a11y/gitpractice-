# create a class called employee and display employee details 
# class employee:
#     def display(self):
#         print("employee Name : Ankitha")
#         print("employee ID : 101")
#         print("employee salary : 25000")
# e1 = employee()
# e1.display()       


# create a class to store student name,age and marks
# class student:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
#     def display(self):
#         print("name:",self.name)
#         print("age:",self.age)
#         print("marks:",self.marks)
# s1 = student("Ankitha",26,85)
# s2 = student("Akshay",27,90) 
# s1.display()
# s2.display()       


# calculate total and average marks
# class student:
#     def __init__(self,name,m1,m2,m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
#     def calculate(self):
#         total = self.m1 + self.m2 + self.m3
#         average = total/3
#         print("name:",self.name)
#         print("total:",total)    
#         print("average:",average)
# s1 = student("Ankitha",80,90,85)
# s1.calculate()  



# add 2 number using a class
# class calculator:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def add(self):
#         print("addition:",self.a + self.b)
# c1 = calculator(10,20)
# c1.add()    



# class and object
# class student:
#     def display(self):
#         print("welcome to python class")
# s1 = student()
# s1.display()        

# constructor
# class student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("name:",self.name)
#         print("age:",self.age)
# s1 = student("ankitha",26)
# s1.display()            


# single inheritance
# class parent:
#     def house(self):
#         print("parent has a house")
# class Child(parent):
#     def car(self):
#         print("child has a car")
# obj = Child()
# obj.house()
# obj.car()                


# multilevel inheritance
# class Grandparent:
#     def display1(self):
#         print("Grandparent class")
# class parent(Grandparent):
#     def display2(self):
#         print("parent class")
# class child(parent):
#     def display3(self):
#         print("child class")
# obj = child()
# obj.display1() 
# obj.display2()    
# obj.display3()           
        

                
# multiple interitance
# class father:
#     def father(self):
#         print("father class")
# class mother:
#     def mother(self):
#         print("mother class") 
# class child(father,mother):
#     def child(self):
#         print("child class") 
# obj = child()
# obj.father() 
# obj.mother()   
# obj.child()                        


# method overriding(polymorphism)
# class parent:
#     def display(self):
#         print("this is parent method")
# class child(parent):
#     def display(self):
#         print("this is child method") 
# obj = child()
# obj.display()   


# encapsulation(private variable)
# class student:
#     def __init__(self):
#         self.__marks = 90
#     def display(self):
#         print("marks:",self.__marks)
# obj = student()
# obj.display()            


# getter and setter
# class student:
#     def __init__(self):
#         self .__marks = 0
#     def get_marks(self):
#         return self.__marks    
#     def set_marks(self,marks):
#         self.__marks = marks
# obj = student()
# obj.set_marks(95)
# print("student marks:",obj.get_marks())           


# abstraction method
# from abc import ABC, abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# obj = Dog()
# obj.sound()


# super() Function
# class Parent:
#     def display(self):
#         print("Parent method")
# class Child(Parent):
#     def display(self):
#         super().display()
#         print("Child method")
# obj = Child()
# obj.display()


# Method Overloading
# class Calculator:
#     def add(self, a, b=0, c=0):
#         print(a + b + c)
# obj = Calculator()
# obj.add(10, 20)
# obj.add(10, 20, 30)
# obj.add(10)


# MRO
class A:
    def display(self):
        print("class A")
class B(A):
    def display(self):
        print("class B")
        super().display()
class C(A):
    def display(self):
        print("class C")
        super().display()
class D(B,C):
    pass
obj = D()
obj.display()
print(D.mro())                            