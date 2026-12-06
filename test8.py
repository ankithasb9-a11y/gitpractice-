# def count(numbers):
#     d = {}
#     for i in numbers:
#         if i in d:
#             d[i] += 1
#         else:
#             d[i] = 1
#     return d
# numbers = [1,2,3,2,4,5,4,1,3]
# print(count(numbers))   

# # take one string and find the vowels
# def find_vowels(text):
#     for i in text:
#         if i in "aeiouAEIOU":
#             print(i)
# text = input("enter a string") 
# find_vowels(text)

# multiplication table
for i in range(1,6):
    for j in range(1,11):
        print(i,"X",j,"=",i*j) 


# cache decorator - store previous results
def cache(func):
    result ={}
    def wrapper(n):
        if n not in result:
            result[n]=func(n)
        return result[n]
    return wrapper
@cache
def square(n):
    print("calculating...")
    return n * n
print(square(5))
print(square(5))                


# Decorator to print a function name
def decorator(func):
    def wrapper():
        print("Function is starting")
        print("Function name:", func.__name__)
        func()
    return wrapper
@decorator
def display():
    print("Hello Python")
display()


# Decorator to convert text into lowercase
def lower(func):
    def wrapper():
        result = func()
        return result.lower()
    return wrapper
@lower
def message():
    return "HELLO PYTHON"
print(message())


# Decorator to check login
def login_required(func):
    def wrapper():
        login = True
        if login:
            func()
        else:
            print("Please login first")
    return wrapper
@login_required
def dashboard():
    print("Welcome to dashboard")
dashboard()