# to calculate the execution time

import time
from functools import wraps
# def check_time(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         start = time.perf_counter()
#         result = func(*args,**kwargs)
#         end = time.perf_counter()
#         total_time = end - start
#         print(f"total time: {total_time:.4f}")
#         return result
#     return wrapper
# @check_time
# def greet(name):
#     print(f"hello {name}")
# greet("nikitha")
# greet("ani")
# greet("anu")


#logger:A logger is used to record information about what happens inside a program
# from datetime import datetime
# def log_check(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         result = func(*args,**kwargs)
#         print("function name: ",func.__name__)
#         print("arguments used are",args,kwargs)
#         current_time = datetime.now()
#         print("current time",current_time)
#         return result
#     return wrapper
# @log_check
# def greet(name):
#     print(f"hello {name}")
# greet("nikitha")

# 3. Decorator with arguments (repeat N times)
# def repaet(n):
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args,**kwargs):
            
#             for i in range(n):
#                 result = func(*args,**kwargs)
#             return result
#         return wrapper
#     return decorator
# @repaet(2)
# def greet():
#     print("hello")
# greet()

#retry
def retry(func):
    def wrapper():
        for i in range(3):
            result = func()
            if result:
                print("Login Successful")
                break
            else:
                print("Wrong password! Try again")
        else:
            print("Account Locked")
    return wrapper


@retry
def login():
    password = input("Enter password: ")

    if password == "1234":
        return True
    else:
        return False


login()
    
