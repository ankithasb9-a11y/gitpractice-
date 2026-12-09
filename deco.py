# def decorator(func):
#     print("A")

#     def wrapper():
#         print("B")
#         func()
#         print("C")

#     return wrapper

# @decorator
# def greet():
#     print("D")

# greet()
# greet()

# def deco(func):
#     def wrapper():
#         print("before execution")
#         func()
#         print("after execution")
#     return wrapper

# @deco
# def greet():
#     print("hello")
# def decorator(func):
#     print("Decorator executed")

#     def wrapper():
#         print("Wrapper executed")
#         func()

#     return wrapper

# @decorator
# def greet():
#     print("Hello")

# print("Main program")
# greet()
# greet()

# def my_decorator(func):
#     def wrapper(a,b):
#         return func(a,b)
#     return wrapper



# @my_decorator
# def add(a, b):
#     return a + b

# print(add(10, 20))

# Create a decorator that prints the result of a function.

# def result_decorator(func):
#     def wrapper(a,b):
#         result = func(a,b)
#         print("result",result)
#         return result
#     return wrapper
# @result_decorator
# def add(a,b):
#     return a+b
# print(add(2,10))


# 1. Print "Multiplication started" before calling the function.
# 2. Execute the original function.
# 3. Store the result.
# 4. Print "Multiplication completed" after execution.
# 5. Return the result.

# def check_result(func):
#     def wrapper(a,b):
#         print("Multiplication started")
#         result = func(a,b)
#         print(result)
#         print("multiplication completed")
#         return result
#     return wrapper
# @check_result
# def multiplication(a,b):
#     return a*b
# multiplication(2,3)

# def chcek_result(func):
#     def wrapper(a,b):
#         print("Function started")
#         result = func(a,b)
#         print("function completed")
#         return result
#     return wrapper
# @chcek_result
# def sub(a,b):
#     return a-b
# sub(1,2)


# def execution_decorator(func):
#     def wrapper(*args,**kwargs):
#         print("before execution")
#         func(*args,**kwargs)
#         print("after execution")
#     return wrapper
# @execution_decorator
# def gree():
#     print("hello")
# @execution_decorator
# def welcome(name):
#     print(f"welcome {name}")
# @execution_decorator
# def bye():
#     print("goodbye")
# gree()
# welcome("nikitha")
# bye()

# from functools import wraps
# def my_decorator(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         print("before execution")
#         result = func(*args,**kwargs)
#         print(result)
#         return result
#     return wrapper
# @my_decorator
# def sub(a,b):
#     """this is new functions"""
#     return a-b
# sub(4,2)
# print(sub.__name__)
# print(sub.__doc__)

# def first_decorator(func):
#     def wrapper():
#         print("First decorator - Before")
#         func()
#         print("First decorator - After")
#     return wrapper


# def second_decorator(func):
#     def wrapper():
#         print("Second decorator - Before")
#         func()
#         print("Second decorator - After")
#     return wrapper


# @first_decorator
# @second_decorator
# def greet():
#     print("Hello World")


# greet()

# def result_decorator1(func):
#     def wrapper(*args,**kwargs):
#         result = func(*args,**kwargs)
#         result=result.upper()
        
#         return result
#     return wrapper
# def result_decorator2(func):
#     def wrapper(*args,**kwargs):
#         result = func(*args,**kwargs)
#         result=result+"!!!"
#         return result
#     return wrapper

# @result_decorator1
# @result_decorator2
# def greet(name):
#     return f"hello {name}"
# print(greet("nikitha"))


def repeat(n):
    def my_decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            if n > 0:
                for i in range(n):
                                result = func(*args, **kwargs)
            
            return result
        return wrapper
    return my_decorator
@repeat(9)
def greet():
    print("hello")
greet()
