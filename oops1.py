class parent:
    def house(self):
        print("parent has a house")
class child(parent):
    def bike(self):
        print("child has a bike")
obj = child()
obj.house()
obj.bike()


# single inheritance
class A:
    def show(self):
        print("Parent")
class B(A):
    pass

obj = B()
obj.show()


# multiple inheritance
class Father:
    def father(self):
        print("Father")
class Mother:
    def mother(self):
        print("Mother")
class Child(Father, Mother):
    pass

obj = Child()
obj.father()
obj.mother()


# multilevel inheritance
class A:
    def show(self):
        print("A")
class B(A):
    pass
class C(B):
    pass

obj = C()
obj.show()


# hierachical inheritance
class Father:
    def house(self):
        print("House")
class Son(Father):
    pass
class Daughter(Father):
    pass

obj = Son()
obj.house()

obj2 = Daughter()
obj2.house()