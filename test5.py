# create a decorator named execution time that calculate and print and apply function that print 1 to 1lakh
# import time
# def execution_time(func):
#     def wrapper():
#         start = time.time()
#         func()
#         end = time.time()
#         print("execution time",end - start)
#     return wrapper
# @execution_time
# def new():
#     for i in range(1,100001):
#         print(i)
# new()   





# Create a decorator that repeats a multiplication function 3 times and returns the final result.

def my_decorator(func):
    def wrapper(n,**kwrgs):
        for i in range(n):
            func(**kwrgs)
        
    return wrapper
    
@my_decorator
def greet(name):
    print(f"hello {name} ")
greet(3,name="nikitha")

