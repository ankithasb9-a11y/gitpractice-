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


# create a function to calculate factorial of a number
def factorail(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact * i
    return fact
n = 5
print("Factorial:",factorail(n))        

# create a function to check whether a number is prime
def prime(num):
    count = 0
    for i in range(1,num+1):
        if num%i==0:
            count += 1
    if count == 2:
        print("prime")
    else:
        print("not prime")
prime(20)                    


# create a function with default arguments to calculate simple interest
def simple_interest(p,r=5,t=2):
    si = (p*r*t)/100
    return si
result = simple_interest(1000)
print("simple_interest:",result)  


# create a function that accepts multiple arguments using *args and return their sum
def add_numbers(*args):
    total = 0
    for num in args:
        total = total + num
    return total
result = add_numbers(10,20,30,40,50) 
print("sum:",result) 

def add(*number):
    sum = 0
    l = [10,20,30,40,50] 
    for i in l:
        sum += i
    return sum
print(add())



# create a function that accepts keyword arguments using **kwargs and student details
def student_detail(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
student_detail(name="ankitha",age=26,course="python",marks=85) 


def student(**details):
    print(details)
student(name="ankitha",age=26,course="python",marks=85)   
 


#create a function to return multiple value
def calculate(a,b):
    return a+b,a-b,a*b,a/b
print(calculate(3,4))

def calculate(a,b):
    sum = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b
    return sum,subtraction,multiplication,division
result = calculate(10,50)
print(result)  


# create a function to check whether a string is a palindrome
def palindrome(string):
    if string == string[::-1]:
        return "palindrome"
    else:
        return "not palindrome"
word = "madam"
print(palindrome(word))  


# create a  recursive function to calculate factorial
def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num-1)
n = 5
print("Factorial:",factorial(n)) 


# create a function that accepts a list and return the sum of all elements
def sum_list(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total
L = [10,20,30,40,50]
results = sum_list(L)
print("sum:",results) 

# lambda function
add = lambda a,b:a+b
print(add(10,20))

sub = lambda a,b:a-b
print(sub(10,20))

mul = lambda a,b:a*b
print(mul(10,20))

div = lambda a,b:a/b
print(div(10,20))

square = lambda n : n * n
print(square(25))

cube = lambda n : n ** 3
print(cube(3))

check = lambda n :"Even" if n%2==0 else "odd"
print(check(10))

largest = lambda a,b:max(a,b)
print(largest(10,20))

largest = lambda a,b,c:max(a,b,c)
print(largest(10,20,50))

check = lambda n :"positive" if n>0 else "negative" if n<0 else "zero"
print(check(-5))

length = lambda s : len(s)
print(length("python"))

reverse = lambda s : s[::-1]
print(reverse("python"))

check = lambda n : "divisible" if n%5==0 else "not divisible"
print(check(25))

add = lambda a,b,c:a+b+c
print(add(10,20,30))

# recursive function
def count(num):
    if num==0:
        return
    print(num)
    count(num-1)
count(3) 

# local variable
def show():
    x=100
    print(x)
show() 

# global variable
x = 100
def show():
    print(x)
show()


# global keyword
x = 80
def change():
    global x
    x = 20
change()
print(x)    










 







