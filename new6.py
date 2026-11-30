num = -58032
small = 1
for i in str(num):
    if int(i)<small:
        small = int(i)
print(small)  

num = 5832
large = 0
for i in str(num): 
    if int(i)>large:
        large = int(i)
print(large)        


num = 123
mul = 1
for i in str(num):
    mul = mul*int(i)
print(mul)    


num = 123456
even = 0
odd = 0
for i in str(num):
    if int(i)%2==0:
        even += 1
    else:
        odd += 1
print(even)
print(odd)        
 