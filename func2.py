# find the square of each number
numbers = [2,3,4,5,6]
def square(n):
    return n*n
result = list(map(square,numbers)) 
print(result) 

# convert number into string
numbers = [10,20,30,40,50]
result = list(map(str,numbers))
print(result)

# convert name into uppercase
names = ["ankitha","nikitha","akshay","arpitha"]
result = list(map(str.upper,names))
print(result)


# filter
# filter even numbers
numbers = [10,15,20,25,30,35]
def even(n):
    return n%2==0
result = list(filter(even,numbers))
print(result) 

# filter positive numbers
numbers = [10,-5,20,-15,30,-7]
results = list(filter(lambda x:x>0,numbers))
print(result)

# filter names starting with A
names = ["Anu","Ram","Ankitha","Raj","Arun"]
results = list(filter(lambda x : x. startswith ("A"),names))
print(results)

names = ["Anu","Ram","Ankitha","Raj","Arun"]
result = list(filter(lambda x : x.startswith ("R"),names))
print(result)

# reduce
# find the sum of all the number
from functools import reduce
numbers = [10,20,30,40,50]
result = reduce(lambda a,b:a+b,numbers)
print(result)

# products of all the number
from functools import reduce
numbers = [10,20,30,40,50]
result = reduce(lambda a,b:a*b,numbers)
print(result)

# find the largest number
from functools import reduce
numbers = [10,20,30,80,70]
result = reduce(lambda a,b:a if a>b else b,numbers)
print(result)



