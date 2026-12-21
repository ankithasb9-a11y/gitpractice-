# create a function that accept the two list and return their common elements
# count how many times each element occur in list in function


# def element(l1,l2):
#     l = []
#     for i in l1: 
#         if i in l2:
#             l.append(i)
#     return l
# l1 = [2,5,7,4,9]
# l2 = [4,8,6,2,9]
# print(element(l1,l2))  


# def count(number):
#     d = {} 
#     for i in number:
#         d[i] = number.count(i)
#     return d 
# number = [2,5,4,2,4,3,8,3]
# print(count(number))       


# def sort_list(l):
#     for i in range(5):
#         for j in range(5):
#             if l[j]>l[i]:
#                 l[i],l[j]=l[j],l[i]
#     return l
# print(sort_list([10,9,6,5,8]))

# Convert ["1", "2", "3"] to ints and square each.

# def square(num):
#     int_data = int(num)
#     return int_data*int_data
# numbers=[3,6,7,8]        
# l = list(map(square,numbers))
# print(l)

# From [5, 12, 8, 130, 44] keep numbers above 10.

# Find the sum of all numbers in a list without using sum() or any built-in function.

# numbers = [10, 20, 30, 40, 50]
# def add_numbers(numbers):
#     total = 0
#     for i in numbers:
#         total=total+i
#     return total
# print(add_numbers(numbers))


# numbers = [10, 20, 30, 40, 50, 60]
# def length(numbers):
#     count = 0
#     for i in numbers:
#         count+=1
#     return count
# print(length(numbers))

# numbers = [10, 15, 20, 25, 30, 35, 40]
# def even_num(numbers):
#     count = 0
#     for i in numbers:
#         if i%2==0:
#             count+=1
#     return count
# print(even_num(numbers))

# numbers = [10, -5, 20, -8, 0, 30, -2]
# def positive(numbers):
#     count = 0
#     for i in numbers:
#         if i>=0:
#             count+=1
#     return count
# print(positive(numbers))


# word = "programming"
# def count_str(word):
#     count = 0
#     for i in word:
#         if i in "aeiou":
#             count+=1
#     return count
# print(count_str(word))

# numbers = [10, 20, 10, 30, 10, 40, 20]
# def num_count(numbers):
#     count=0
#     for i in numbers:
#         if i==10:
#             count+=1
#     return count
# print(num_count(numbers))


# numbers = [10, 20, 10, 30, 20, 10, 40]
# def occurance(numbers):
#     f={}
#     for i in numbers:
#         if i in f:
#             f[i]+=1
#         else:
#             f[i]=1
#     return f
# print(occurance(numbers))


# word = "banana"
# def count_ch(word):
#     f = {}
#     for i in word:
#         if i in f:
#             f[i]+=1
#         else:
#             f[i]=1
#     return f
# print(count_ch(word))

# word = "programming"
# def count_vowel(word):
#     f={}
#     for i in word:
#         if i in "aeiou":
#             if i in f:
#                 f[i]+=1
#             else:
#                 f[i]=1
#     return f
# print(count_vowel(word))

# word = "programming"
# def non_repeat(word):
#     f={}
#     for i in word:
#         if i in f:
#             f[i] += 1
#         else:
#             f[i] = 1
#     for i in word:
#         if f[i]==1:
#             return i
#     return None
# print(non_repeat(word))