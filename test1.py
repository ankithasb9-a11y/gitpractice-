# create function add two number
def add(a,b):
    return a+b
result = add(10,20)
print(result)  


# create function to check even or odd
def check(num):
    if num%2==0:
        print("even number")
    else:
        print("odd number")
check(10) 

# create a function with return largest number
def largest(a,b,c):
    if a>b & a>c:
        return a
    elif b>a & b>c:
        return b
    else:
        return c 
result = largest(10,75,80)
print(result)               
    
