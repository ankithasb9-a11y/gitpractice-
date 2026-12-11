# def even(number):
#     if number%2==0:
#         print("even")
#     else:
#         print("it is not even")
# def odd(i):
#     if i%2!=0:
#         print("odd")
#     else:
#         print("it is not odd") 
# def prime(n):
#     count = 0
#     for i in range(1,n+1):
#         if n%i==0: 
#             count+=1
#     if count == 2:
#         print("it is prime")
#     else:
#         print("it is not prime") 


n = int(input("enter a number"))
rev = 0
while n>0:
    digit = n%10
    rev=rev*10+digit
    n=n//10
print("reversed number",rev)               