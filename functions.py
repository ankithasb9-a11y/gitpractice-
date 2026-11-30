# def calculate():
#     return 25

# print(calculate())

# def calculate():
#     print(25)

# result = calculate()
# print(result)


# def demo():
#     return "First"
#     return "Second"

# print(demo())


# def check(number):
#     if number > 10:
#         return "Large"

#     return "Small"

# print(check(15))
# print(check(5))

# def calculate(a, b):
#     return a + b, a * b

# result = calculate(4, 6)
# print(result)

# def outer():
#     def inner():
#         print("Inside inner")

    # print("Inside outer")   #here outer firts execute then inner
#     inner()

# outer()


# def fact(num):
#     fact = 1
#     for i in range(1,num+1):         #for factorail of a number
#         fact = i*fact
#     print(fact)
# fact(3)


# def outer():
#     def inner():
#         return 100

#     return inner

# result = outer()
# print(result)


# def first():
#     return 5

# def second(function):
#     return function() * 3

# print(second(first))

# def outer():
#     def inner():
#         return "Python"

#     return inner()

# print(outer())

# def add(a, b):
#     print(a + b)

# result = add(10, 20)


# def outer():
#     def inner():
#         print("Hello")

#     return inner

# outer()


# def get_status(score):
#     if score >= 40:
#         return "Pass"
#     return "Fail"

# print(get_status(20))

# def get_details():
#     return "Ravi", 25, "Python"

# name, age = get_details()
# print(name, age)


# def square(number):
#     return number ** 2

# def process(function, value):
#     return function(value)

# print(process(square, 10))




# Write a function get_min_max(numbers) that returns the smallest and largest values from a list.
# Write a function calculate(a, b) that returns the sum, difference, product, and quotient of two numbers.
# Write a function get_student() that returns a dictionary containing a student's name, age, and course.
# Write a function count_vowels(text) that returns the number of vowels in a string.
# Write a function get_positive_numbers(numbers) that returns a list containing only positive numbers.

# Write a function multiply(a, b) that returns the product of two numbers.

# def mul(a,b):
#     return a*b
# # new = mul(4,5) # storing the value in variable
# # print(new)
# print(mul(2,3)) # it will giv eboth print And return


# Write a function is_even(number) that returns True if the number is even and False otherwise.
# def is_even(num):
#     if num%2==0:
#         return True
#     return False
# print(is_even(57))
#
# new = is_even(7)
# print(new)

# Write a function get_min_max(numbers) that returns the smallest and largest values from a list.
def get_min_max(num):
    
    largest = num[0]
    smallest = num[0]
    for num in l:
        if num > largest:
            largest = num
            
        if num < smallest:
            smallest = num
    return smallest,largest
l=[28,5,89,90]
print(get_min_max(l))     




        