# create a class called employee and display employee details 
class employee:
    def display(self):
        print("employee Name : Ankitha")
        print("employee ID : 101")
        print("employee salary : 25000")
e1 = employee()
e1.display()       


# create a class to store student name,age and marks
class student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("marks:",self.marks)
s1 = student("Ankitha",26,85)
s2 = student("Akshay",27,90) 
s1.display()
s2.display()       


# calculate total and average marks
class student:
    def __init__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    def calculate(self):
        total = self.m1 + self.m2 + self.m3
        average = total/3
        print("name:",self.name)
        print("total:",total)    
        print("average:",average)
s1 = student("Ankitha",80,90,85)
s1.calculate()  



# add 2 number using a class
class calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def add(self):
        print("addition:",self.a + self.b)
c1 = calculator(10,20)
c1.add()            