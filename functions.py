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
# def get_min_max(num):
    
#     largest = num[0]
#     smallest = num[0]
#     for num in l:
#         if num > largest:
#             largest = num
            
#         if num < smallest:
#             smallest = num
#     return smallest,largest
# l=[28,5,89,90]
# print(get_min_max(l))     



# Create an outer function calculate_square(number) that contains an inner function square(value). Return the square of the given number.

# def calculate_square(number):
#     def square(value):
#         return value**2
#     return square(number)
# print(calculate_square(9))


# Create a function calculate_numbers(a, b) with two nested functions: one to calculate the sum and another to calculate the product. Return both results.

# def calculate_numbers(a, b):
#     def add(a,b):
#         return a+b
#     def mul(a,b):
#         return a*b
#     return add(a,b),mul(a,b)
# print(calculate_numbers(2, 3))

# Create a function format_name(first_name, last_name) that contains an inner function to join the names and returns the full name in uppercase.

# def format_name(first_name, last_name):
#     def join_name(first_name, last_name):
#         return first_name.upper()+last_name.upper()
#     return join_name(first_name, last_name)
# print(format_name("nikitha","shetty"))


# Create an outer function check_number(number) with an inner function that checks whether the number is divisible by 5. Return the result from the outer function.
# def check_number(number):
#     def div(number):
#         if number%5==0:
#             return "num is dibisible by 5"
#         return "num is not dibisible by 5"
#     return div(number)
# print(check_number(4))

# Create a function get_message(name) that defines an inner function to create a welcome message. Return the message from the outer function.
# def get_message(name):
#     def greet(name):
#         print(f"hello {name} welcome to new course")
#     greet(name)
# get_message("nikitha")

# Create a function apply_twice(function, number) that applies the passed function to the number two times.
#  Test it using a function that adds 3 to a number.

# def add(num):
#     return num+3
# def apply_twice(function, number):
#     return add(number)
# print(apply_twice(add, 3))

# Write a function run_tasks(tasks) where tasks is a list of function objects. Execute each function in the list in order.

# def run_tasks(tasks,a,b):
#     for task in tasks:
#         print(task(a,b)) 
# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# run_tasks([add,sub,mul],1,2)


# Write a function apply_condition(condition_function, numbers) that returns a list of values for which the supplied condition returns True.
# Test with conditions for positive numbers, numbers greater than 50, and multiples of 3.

# def apply_condition(condition_function, numbers):
#     for condition in condition_function:
#         result = []
#         for num in numbers:
#             if condition(num):
#                 result.append(num)
#         print(result)

# def pos_num(number):
#     return number>0
    
# def num_gre(number):
#     return number>50
# def num_mul(number):
#     if number%3==0:
#         return True
# apply_condition([pos_num,num_gre,num_mul], [18,23,45])


# Write a function process_students(function, students) where students is a list of dictionaries. 
# Pass a function that returns each student's name and another function that returns each student's marks.

# def process_students(functions, students):
#     for student in students:
#         for function in functions:
#             print(function(student))

# def stud_name(student):
#     return student["name"]
# def stud_marks(student):
#     return student["marks"]
# students = [
#     {"name": "Nikitha", "marks": 78},
#     {"name": "Anu", "marks": 85},
#     {"name": "Ani", "marks": 90}
# ]
# process_students([stud_name,stud_marks], students)


#create a function to return multiple value
# def calculate(a,b):
#     return a+b,a-b,a*b,a/b
# print(calculate(3,4))


# check primt or not

def check_prime(num):
    count = 0
    for i in range(1,num+1):
        if num%i == 0:
            count += 1
    if count == 2:
        return "prime"
    return "not prime"
print(check_prime(20))
 
