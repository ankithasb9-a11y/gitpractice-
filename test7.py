# user regsistration api you need dispay the username and welcome msg after registraation by reusing the function

# def greet(name):
#     print(f" hii {name} welcome to new course ")
# def registration_done(func,name):
#     func(name)
# registration_done(greet,"nikitha")


# def order(order_details):
#     return order_details
# order_details= {"order_id":12,"order_name":"new","order_amount":120}
# print(order(order_details))



# You need a function that returns a student's name, total marks, and average marks. How can you return all three values?

# def student_info(student_name,total_marks,average_marks):
#     return student_name,total_marks,average_marks
# print(student_info("nikitha",567,234))


#to find missing number
num = [2,4,5,7]
def find_missing(num):
    missing = []
    for i in range(1,11):
        if i not in num:
            missing.append(i)
    return missing
print(find_missing(num))

        
