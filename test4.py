# create a decorator that prints the function
def my_decorator(func):
    def wrapper():
        print("before function")
        func()
        print("after function")
    return wrapper
@my_decorator
def greet():
    print("hello")
greet()    

