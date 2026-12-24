class  rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2 * (self.length + self.breadth)
r1 = rectangle(10,5) 
print("length:",r1.length)
print("breadth:",r1.breadth)
print("area:",r1.area())
print("perimeter",r1.perimeter())  
