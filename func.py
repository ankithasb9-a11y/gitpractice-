# function 
def greet():
    print("hello")
greet()  


# types of function
# built in function
a = (10,20,30,40)
print(len(a))
print(max(a))
print(min(a))
print(type(a))
print(sum(a))
print(input(a))


# user defined function
def add():
    a = 10
    b = 20
    print(a+b)
add()    

# four types of user defined function
# without arguments and without return values
def add():
    a = 10
    b = 20
    print(a+b)
add()    

# with arguments and without return values
def add(a,b):
    print(a+b)
add(10,30)   

# without arguments and with return values
def add():
    a = 20
    b = 30
    return a+b
result = add()
print(result)  

# with arguments and with return values
def add(a,b):
    return a+b
result = add(30,40)
print(result)  


# important function concept
# parameter and arguments
def greet(name):
    print("hello",name)
greet("Ankitha") 

# default argument
def greet(name = "Ankitha"):
    print("Hello",name)
greet()  

def greet(name = "Ankitha"):
    print("Hello",name)
greet("priya")  

# keyword arguments
def student(name,age):
    print(name,age)
student(age = 25,name = "Ram")

# positional arguments
def add(a,b):
    print(a + b)
add(10,20)  

# arbitary positional arguments(*args)
def add(*numbers):
    print(numbers)
add(10,20,30,40) 

# arbitary keyword arguments(**kwargs)
def students(**details):
    print(details)
students(name="ram",age=25,city="bangalore")  

# nested function 
def outer():
    def inner():
        print("inner function")
    inner()
outer()

def add():
    print(10+20)
result = add()
print(result) 

# addition of two numbers
def add(a,b):
    return a+b
result = add(10,20)
print(result)  

# check even or odd 
def check(num):
    if num%2==0:
        print("even number")
    else:
        print("odd number")
check(10)   

# factorial of a number
def factorial(num):
    fact = 1
    for i in range(1,6):
        fact = fact * i
    print(fact)
factorial(5)        






