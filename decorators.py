# # simple decorator program
# def mydeco(func):
#     def wrapping():
#         print("before function")
#         func()
#         print("after function")
#     return wrapping
# @mydeco
# def greet():
#     print("hello all")
# greet()

# # decorators to convert output into uppercase
# def upper_decorator(func):
#     def wrapper():
#         result = func()
#         return result.upper()
#     return wrapper
# @upper_decorator
# def message():
#     return "hello python"
# print(message()) 

# # decorator with arguments
# def my_decorator(func):
#     def wrapper(name):
#         print("welcome")
#         func(name)
#     return wrapper
# @my_decorator
# def greet(name):
#     print("hello",name)
# greet("Ankitha")

# # decorator to checks even or odd 
# def check_number(func):
#     def wrapper(num):
#         if num%2==0:
#             print("it is a even number")
#         else:
#             print("it is a odd number") 
#     return wrapper
# @check_number 
# def display(num):
#     print("Number:",num)
# display(6)
# display(7) 

# # decorator to execute a function twice
# def repeat(func):
#     def wrapper():
#         func()
#         func()
#     return wrapper
# @repeat
# def hello():
#     print("hello world")
# hello() 

# #decorator to execute a function thrice
# def repeat(func):
#     def wrapper():
#         func()
#         func()
#         func()
#     return wrapper
# @repeat
# def hello():
#     print("hello world")
# hello() 

# def repeat(func):
#     def wrapper():
#         for i in range(3):
#             func()
#     return wrapper
# @repeat
# def hello():
#     print("hello world")
# hello() 


# # decorator to calculate the square of a number
# def square_decorator(func):
#     def wrapper(num):
#         result = func(num)
#         return result * result
#     return wrapper
# @square_decorator
# def number(num):
#     return num
# print(number(5))            


# # decorator to check positive and negative number
# def check_number(func):
#     def wrapper(num):
#         if num>0:
#             print("positive number")
#         elif num<0:
#             print("negative number") 
#         else:
#             print("zero")  
#         func(num)
#     return wrapper
# @check_number
# def display(num):
#     print("number:",num)
# display(10)
# display(-5)
# display(0) 

# time decorator - calculate execution time
import time
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("time taken:",end - start)
    return wrapper
@timer
def display():
    print("hello world")
display()  


# permission decorator - check access
def permission(func):
    def wrapper():
        password = "123"
        if password == "123":
            print("access granted")
            func()
        else:
            print("access denied")
    return wrapper
@permission
def dashboard():
    print("welcome to dashboard") 
dashboard()               

# multiple decorators on one function
def first(func):
    def wrapper():
        print("First decorator")
        func()
    return wrapper
def second(func):
    def wrapper():
        print("Second decorator")
        func()
    return wrapper
@first
@second
def display():
    print("Hello Python")
display()

#Decorator with a recursive function (Factorial)
def my_decorator(func):
    def wrapper(n):
        print("Calculating factorial")
        return func(n)
    return wrapper
@my_decorator
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))

# decorator to add two numbers in python
def my_decorators(func):
    def wrapper(a,b):
        print("adding two numbers")
        result = func(a,b)
        return result
    return wrapper
@my_decorators
def add(a,b):
    return a + b
print(add(10,20))

# decorators to count the number of occurences of each character in a string
def my_decorators(func):
    def wrapper(text):
        result = func(text)
        return result
    return wrapper
@my_decorators
def count_occurance(text):
    count = {}
    for i in text:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1
    return count
print(count_occurance("python"))            
