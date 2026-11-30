# numbers = [10,15,20,25,30,35,40,45]
# even_list = numbers[::2]
# odd_list = numbers[1::2]
# print(numbers)
# print(even_list)
# print(odd_list)

#factorial of a number
num = 5
fact = 1
for i in range(1,num+1):
    fact = fact*i
print("Factorial:",fact) 

#count the vowels
s = "python programming"
count = 0
for ch in s:
    if ch in "aeiou":
        count+=1
print("vowel count:",count)  

 #palindrome
s = "madam"
rev = ""
for ch in s:
    rev = ch + rev
print(rev)
if rev == s:
    print("it is palindrome")
else:
    print("not palindrome")


#multiplication table
num = 5
for i in range(1,11):
    print(num,"X",i,"-",num*i)


#prime numbers
num = 7
count = 0
for i in range(1,num+1):
    if num%i==0:
        count+=1
if count==2:
    print("prime number")
else:
     print("not a prime number")

# fibonacci series
a = 0
b = 1
for i in range(10):
    print(a)
    c = a + b
    a = b
    b = c

# factorial of a number
num = 5
fact = 1
while num > 0:
    fact = fact*num
    num = num - 1
print("Factorial:",fact) 

# count the vowels
s = "hello world"
count = 0
i = 0
while i < len(s):
    if s[i] in "aeiou":
        count = count + 1
    i = i + 1
print("Number of vowels:", count)

# multiplication table
num = 5
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i = i + 1

# palindrome 
num = 121
temp = num
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome") 

# prime number
num = 7
i = 1
count = 0
while i <= num:
    if num % i == 0:
        count = count + 1
    i = i + 1
if count == 2:
    print("Prime number")
else:
    print("Not a prime number")

# fibonacci series
a = 0
b = 1
i = 1
while i <= 10:
    print(a)
    c = a + b
    a = b
    b = c
    i = i + 1 
    





