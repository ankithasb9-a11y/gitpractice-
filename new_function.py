# count=[]
# def new():
#     count.append([23,56,89,90])
#     return count
# print(new())

# count = 0
# def inc():
#     global count
#     count += 1
#     return count
# print(inc())


# import time
# from functools import wraps
# def check_time(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         start = time.time()
#         result = func(*args,**kwargs)
#         end = time.time()
#         total_time=end-start
#         print(total_time)
#         return result
#     return wrapper
# @check_time
# def greet():
#     print("hello world")
# greet()



with open("new1.txt","r") as f:
    data=f.read()
    count_upper=0
    count_lower=0
    for i in data:
        if i == i.lower():
            count_lower+=1
        else:
            count_upper+=1
    print(count_lower,count_upper)

            
