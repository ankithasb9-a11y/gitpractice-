# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     return a/b

# create a module containing a function to find the square of number
# def find_square(n):
#     return n*n

# import multiple functions from a modules
# def add(a,b):
#     return a+b
# def mul(a,b):
#     return a*b
# def square(n):
#     return n*n

# import a module using alias
# def add(a,b):
#     return a+b

# create a module to check even or odd
# def check(n):
#     if n%2==0:
#         return "even"
#     else:
#         return "odd"


# create a module to find the largest of three numbers
# def largest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>c:
#         return b
#     else:
#         return c


#create a module to calculate factorial
# def fact(n):
#     result = 1
#     for i  in range(1,n+1):
#         result = result*i
#     return result  


#create a module to count vowels 
# def count_vowels(text):
#     count = 0
#     for i in text:
#         if i in "aeiouAEIOU":
#             count += 1
#     return count         


 
#import all function using *
# def name():
#     print("Ankitha")
# def course():
#     print("python")    
      


# prime number
# def prime(n):
#     count = 0 
#     for i in range(1,n+1):
#         if n%i==0:
#             count+=1
#     if count == 2:
#         print("it is prime")
#     else:
#         print("not prime") 
# prime(7)           


# factorail of number
# def fact(n):
#     fact = 1
#     for i in range(1,6):
#         fact = fact * i
#     return fact    


# palindrome
# def palindrome(s):
#     if s == s[::-1]:
#         return  "palindrome"
#     else:
#         return  "not palindrome"    


# largest of three numbers module
# def largest(a,b,c):
#     if a>b and a>c:
#         return a
#     elif b>c:
#         return b
#     else:
#         return c   


# vowel counting module
# def count(s):
#     total = 0
#     for i in s:
#         if i in "aeiouAEIOU":
#             total += 1
#     print("vowels:",total)


# multiplication table 
# def multiplication(n):
#     for i in range(1,11):
#         print(n,"x",i,"=",n*i) 


# def table():
#     for i in range(1,6):
#         for j in range(1,11):
#             print(i,"x",j,"=",i*j)
#             print()   


# reverse a module
# def rev(n):
#     rev = 0
#     while n>0:
#         digit = n%10
#         rev = rev*10+digit
#         n = n//10
#     print(rev)    



# sum of digit
# def total(n):
#     total = 0
#     while n>0:
#         digit = n%10
#         total = total+digit
#         n = n//10
#     print(total)    


# list sum module
# def total(a):
#     print(sum(a))

# find the second largest
# def largest(a):
#     a = list(set(a))
#     a.sort()
#     print(a[-2])


# generate random number module
# import random
# def generate():
#     print(random.randint(1,100))


# square and cubes
# def square(n):
#     print(n*n)
# def cube(n):
#     print(n*n*n)    


# student details
def details():
    name="Ankitha"
    age=26
    course="python"
    print("Name:",name)
    print("age:",age)
    print("course:",course)
    
