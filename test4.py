#shadowing
# x = 10
# def new():
#     x=20
#     print(x)
# new()
# print(x) 

# def new():
#     count = 0
#     def inc():
#         nonlocal count
#         count += 1
#         return count
#     return inc
# out = new()
# print(out())
# print(out())
# print(out())

# def login():
#     password = 1234
#     def check_login():
#         if password!= 1234:
#             print("attempt failed")
#         else:
#             print("login successful")
#         return check_login

# out = login()
# print(out)
def login():
    attempts = 0
    def check_login(password):
        nonlocal attempts
        attempts += 1
        if password == "nikitha123":
            print("login is successful")
        if password != "nikitha123":
            print("invalid password")
        
        if attempts >= 5:
            print("attempts closed")
        print("attempts",attempts)
    return check_login
user = login()
user("nikitha12")
user("nikitha124")
user("nikitha125")
user("nikitha125")
user("nikitha125")

# create a python module named calculator.py containing 

# create a decorator named execution time that calculate and print and apply function that print 1 to 1lakh




