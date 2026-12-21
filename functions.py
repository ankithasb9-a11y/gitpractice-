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

# def check_prime(num):
#     count = 0
#     for i in range(1,num+1):
#         if num%i == 0:
#             count += 1
#     if count == 2:
#         return "prime"
#     return "not prime"
# print(check_prime(20))

# def calculate(a,b):
#     return add(a,b),sub(a,b)
# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# print(calculate(2,3))

# def check_palindrome(l):
#     for i in l:
#         if i == i[::-1]:
#             print(f"{i} is a palindrome")
#         else:
#             print(f"{i} not a palindrome")
# test = ["madam","track","text"]
# check_palindrome(test)



# check_number = lambda number:"even" if number%2==0 else "odd"
# print(check_number(7))


# def square(num):
#     for i in num:
#         print(i**2)
# l = [2,3,4,5]
# square(l)


# l = [1,2,3,4]
# def square(l):
#     l1=[]
#     for i in l:
#         l1.append(i**2)
#     return l1
# print(square(l))


# Write a function count_vowels(text) that returns the number of vowels in a string.
# test = "education"
# def count_vowels(test):
#     count = 0
#     for ch in test:
#         if ch in "aeiou":
#             count += 1
#     return count
    
# print(count_vowels(test))


# Create a function calculate_numbers(a, b) with two nested functions: 
# one to calculate the sum and another to calculate the product. Return both results.


# def calculate_numbers(a, b):
#     def add(a,b):
#         return a+b
#     def sub(a,b):
#         return a-b
#     return add(a,b),sub(a,b)
# print(calculate_numbers(5,4))


# def student(**details):
#     return details
# print(student(name="nikitha",age=23,city="banglore"))

# You need to process a list of student marks using different rules. How can passing a function as an argument help avoid writing separate processing loops?
# A function prints a calculated value, but another function needs to use that value. What change should you make?
# You need a function that returns a student's name, total marks, and average marks. How can you return all three values?
# You have a function that performs a task, and you want another function to execute that task before and after displaying status messages. How would you pass the task as an argument?
    


# You are building a calculator. How would you design one function that can perform addition, subtraction, 
# multiplication, or division by receiving the operation as a function argument?

# def calculator(*funcs,a=2,b=5):
#     l =[]
#     for func in funcs:
#         l.append(func(a,b))
#     print(l)
# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     return a/b
# calculator(add,sub,mul,div)


# def simple_interest(p,t=3,r=10):
#     return p*t*r/100
# print(simple_interest(1000))


# A function prints a calculated value, but another function needs to use that value. 
# What change should you make?

# def calculated_value(a,b):
#     return a+b
# def func(a,b):
#     return calculated_value(a,b)
# print(func(4,5))


# You need to process a list of student marks using different rules.
#  How can passing a function as an argument help avoid writing separate processing loops?
# marks=[68,80,-2,56]
# def student_marks(marks):
#     for i in marks:
#         if i<0:
#             print("invalid marks")
#         elif i>100:
#             print("invalid marks")
#         elif i>=35:
#             print("pass")
#         elif i<35 and i>0:
#             print("fail")
    
# def students_details(marks):
#     return student_marks(marks)
# students_details(marks)


# A1. Discount and tax. An e-commerce app gives a discount, then adds tax on the discounted amount.

# def discount_amount(discount,tax,price = 1000):
#     amount_discount = price*discount/100
#     amount=price - amount_discount
#     after_tax=amount*tax/100
#     final_amount = amount+after_tax
#     return final_amount
# print(discount_amount(10,8))


# Write a function withdraw(balance, amount) that rejects invalid amounts and insufficient balance,
#  and otherwise returns the new balance. (return, validation)



# def withdraw(balance, amount):
#     if amount<=0:
#         print("invalid amounts")
#     elif amount>balance:
#         print("insufficient balance")
#     else:
#         print(balance-amount)
# withdraw(2000, 1900)


# text = "apple banana apple mango banana apple"

# words = text.split()

# def freq(words):
#     freq={}
#     for word in words:
#         if word in freq:
#             freq[word]+=1
#         else:
#             freq[word]=1
#     return freq

        
         
# print(freq(words))


# Password policy. Write a function that returns True only if the password has at least 8 characters, 
# an uppercase letter,a lowercase letter, a digit and a special character. Then write a second 
# function that returns every rule that failed. (validation)

# def check_password(password):
#     if len(password)<8:
#         return "password should contain atleast 8 character"
#     elif not any(ch.isupper() for ch in password):
#         return "one uppercase required"
#     elif not any(ch.islower() for ch in password):
#         return "one lowercase required"
#     elif not any(ch.isdigit() for ch in password):
#         return "one digit required"
#     elif not any(not ch.isalnum() for ch in password):
#         return "one special character required"
#     else:
#         return "strong password"

# print(check_password("Nikitha123"))


# user regsistration api you need dispay the username and welcome msg after registraation by reusing the function

# def greet(name):
#     print(f" hii {name} welcome to new course ")
# def registration_done(func,name):
#     func(name)
# registration_done(greet,"nikitha")


# def order(order_details):
#     return order_details
# order_details= {"order_id":12,"order_name":"new","order_amount":120}
# print(order(order_details))



# You need a function that returns a student's name, total marks, and average marks. How can you return all three values?

# def student_info(student_name,total_marks,average_marks):
#     return student_name,total_marks,average_marks
# print(student_info("nikitha",567,234))


#to find missing number
# num = [2,4,5,7]
# def find_missing(num):
#     missing = []
#     for i in range(1,11):
#         if i not in num:
#             missing.append(i)
#     return missing
# print(find_missing(num))

# A customer purchases a product. 
# Write a function that accepts the product price and quantity and returns the total bill.

# def product(price,quantity):
#     total_bill = price*quantity
#     return total_bill
# print(product(200,2))

# 2. Employee salary calculation

# # An employee receives a basic salary. Calculate the final salary by adding HRA (20%) and DA (10%).
# def employee_salary(salary):
#     salary_hra=salary*20/100
#     salary_da=salary*10/100
#     final_salary=salary+salary_da+salary_hra
#     return final_salary
# print(employee_salary(2000))


# 3. Movie ticket booking

# A cinema charges ₹150 per ticket. Write a function that accepts the number of tickets and
#  calculates the total amount.
#  If the customer is a child, give a 20% discount.

# def movie_ticket(num_ofticket,amount=150,age=10):
#     if age<=10:
#         amount_discount=amount*20/100
#         discount=amount-amount_discount
#         final_amount=discount*num_ofticket
#         return final_amount
#     else:
#         final_amount=amount*num_ofticket
#         return final_amount

# print(movie_ticket(num_ofticket=2))







# 4. Student result

# Write a function that accepts a student's name and marks in three subjects. 
# Calculate the total and average. Return all three values.
# If average is 40 or above, return "Pass".



# Otherwise, return "Fail".



# def stduent(name,marks1,marks2,marks3):
#     total=marks1+marks2+marks3
#     avg=total/3
#     if avg>40:
#         print("pass")
#     else:
#         print("fail")
#     return name,total,avg
# print(stduent("nikitha",20,10,89))










# 5. Electricity bill

# An electricity company charges:
# - First 100 units: ₹2 per unit.
# - Next 100 units: ₹3 per unit.
# - Above 200 units: ₹5 per unit.
# Write a function to calculate the electricity bill.


# def electricity_bill(units):
#     if units == 100:
#         bill=units*2
#         return bill
#     elif units == 200:
#         bill=(units-100)+units*3
#         return bill
#     elif units>200:
#         bill=(units-200)+units*5
#         return bill
#     return bill

# print(electricity_bill(200))

# A food delivery application follows these rules:
# - Order above ₹500 → Free delivery.
# - Order between ₹200 and ₹500 (inclusive) → ₹30 delivery.
# - Order below ₹200 → ₹50 delivery.
# Write a function food_delivery(amount) that:
# 1. Accepts the order amount.
# 2. Checks the delivery charge.
# 3. Adds the delivery charge to the order amount.
# 4. Returns the final bill.

# def food_delivery(order_amount):
#     if order_amount > 500:
#         final_bill=order_amount
#         print(f"Free delivery and bill is {order_amount}")
#     elif 200 <= order_amount <= 500:
#         delivery_charge=30
#         final_bill=order_amount+delivery_charge
#         print(f"final bill with delivery charge {final_bill}")
#     elif order_amount<200:
#         delivery_charge=50
#         final_bill=order_amount+delivery_charge
#         print(f"final bill with delivery charge{final_bill}")
    
# food_delivery(100)

# A company calculates employee bonuses based on experience and salary.

# Rules:
# - Experience above 5 years → 15% bonus.
# - Experience between 3 and 5 years (inclusive) → 10% bonus.
# - Experience below 3 years → 5% bonus.
# - If salary is below ₹15,000, the employee receives an additional ₹1,000.

# def calculate_bonus(salary,experience):
#     if experience>5:
#         salary_bonus=salary*15/100
#         final_salary=salary+salary_bonus
#         return final_salary
#     elif 3<=experience<=5:
#         salary_bonus=salary*10/100
#         final_salary=salary+salary_bonus
#         return final_salary
#     elif experience<3:
#         salary_bonus=salary*5/100
#         final_salary=salary+salary_bonus
#         return final_salary
#     elif salary<15000:
#         final_salary=salary+1000
#         return final_salary
     
# print(calculate_bonus(15000,2))

# numbers=[2,3,4,7,8]
# new = list(map(lambda n:str(n),numbers))
# print(new)

# sentence = "apple mango apple orange mango apple"
# word = sentence.split()
# f={}
# def cout_freq(word):
#     for i in word:
#         if i in f:
#             f[i]+=1
#         else:
#             f[i]=1
#     return f
# print(cout_freq(word))


# with open("data.txt","w") as f:
#     f.write("good noon")
# f = open("data.txt","w")

# f.close()
# print(f.closed)

# with open("data.txt", "w+") as f:
#     f.write("Hello Python")

#     f.seek(0)

#     data = f.read()
#     print(data)
