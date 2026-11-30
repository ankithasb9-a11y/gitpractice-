
# "pending",
#     "shipped",
#     "delivered",
#     "cancelled",
#     "processing"


# payment = input("enter (failed/successfull)")
# delivered = input("enter (pending/delivered/cancelled/processing)")

# if payment == "success":
#     print("payment successfull")
# elif payment == "failed":
#     print("payment is failed") 
# elif delivered == "pending":
#     print("payment is still in pending")
# elif delivered == "delivered":
#     print("product is delivered")
# elif delivered == "cancelled":
#     print("product are cancelled")
# elif delivered == "processing":
#     print("product delivering is in process")



# delivered = input("enter (pending/delivered/cancelled/processing)")

# match delivered:
#     case "pending":
#         print("payment in pending")
#     case "delivered":
#         print("product delivered")
#     case "cancelled":
#         print("product cancelled")
#     case "processing":
#         print("product processing")
#     case _:
#         print("payment is failed")

# numbers = [45,72,80,19,8,90]
# largest=second_largest=numbers[0]
# for num in numbers:
#     if num > largest:
#         second_largest = largest
#         largest = num

#     elif num > second_largest and num != largest:
#         second_largest = num
        
# print("second_largest",second_largest)
# print("largest: ",largest)


# def add(a, b):
#     result = a + b
#     return result

# answer = add(10, 20)
# print(answer)

# def outer():
#     def inner():
#         print("Hello from inner function")

#     return outer()

# # result = outer()
# # result()
# outer()
# # print(result)


# def outer():
#     def inner():
#         print("Hello from inner function")

    # return 

# result = outer()
# print(result)
# print(outer())



def greet():
    print("hello")
def display(func):
    func()
display(greet)
    

