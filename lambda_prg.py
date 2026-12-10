# A lambda that returns "Adult" or "Minor" from an age.

# age=lambda age: "adult" if age>18 else "minor"
# print(age(19))

# Sort [("pen", 10), ("bag", 1500), ("book", 250)] by price, descending.
# new = [("pen", 10), ("bag", 1500), ("book", 250)]
# arrange=list(sorted(new,key = lambda x:x[1],reverse=True))
# print(arrange)






# Find the student with the highest marks in [("A", 70), ("B", 90)] using max.
# marks=[("A", 70), ("B", 90)]
# marks_max = max(sorted(marks,key=lambda x:x[1]))
# print(marks_max)


# names = ["john", "alex", "sam", "david"]
# func = lambda x:x.upper()
# names_upper = list(map(func,names))
# print(names_upper)

# names = ["Alex", "John", "Anu", "David", "Andrew"]
# func= lambda x:x.startswith("A")
# result = list(filter(func,names))
# print(result)

# data = [(10, 20), (50, 30), (15, 25)]
# func = lambda x:x[0] if x[0]>x[1] else x[1]
# result = list(map(func,data))
# print(result)

# Filter students who scored 40 or above using lambda and filter().
# students = [
#     {"name": "John", "marks": 75},
#     {"name": "Alex", "marks": 30},
#     {"name": "Sam", "marks": 85},
#     {"name": "David", "marks": 35}
# ]
# func= lambda students:[student for student in students if students["marks"]>40]
# result=list(filter(func,students))
# print(result)


# numbers = [10, 15, 20, 25, 30, 35, 40, 45]
# func=lambda x:[x*x for x in numbers if x%5==0]
# print(func(numbers))

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# func = lambda x:[x*10 for x in numbers if x%2==0]
# print(func(numbers))


# # - Even number → divide by 2.
# # - Odd number → multiply by 3.
# numbers = [12, 5, 18, 7, 20, 3, 25, 10]
# func = lambda x:"even" if x%2==0 else "odd"
# print(func(numbers))

# Write a Python program using lambda wherever appropriate.
# 1. Use filter() to select employees whose salary is greater than 30,000.
# 2. Use map() to extract only their names.
# 3. Use map() to increase each selected employee's salary by 10%.
# 4. Use sorted() to sort employees by salary in descending order.
# 5. Use lambda with a conditional expression to classify employees:
#    - Salary >= 60,000 → "High"
#    - Salary >= 40,000 → "Medium"
#    - Otherwise → "Low"


employees = [
    {"name": "John", "department": "IT", "salary": 50000},
    {"name": "Alex", "department": "HR", "salary": 30000},
    {"name": "Sam", "department": "IT", "salary": 70000},
    {"name": "David", "department": "HR", "salary": 45000},
    {"name": "Anu", "department": "IT", "salary": 25000},
    {"name": "Peter", "department": "Sales", "salary": 60000}
]
# # 1. Use filter() to select employees whose salary is greater than 30,000.
# func1 = lambda x:[x for x in employess if x>30000]
# # 2. Use map() to extract only their names.
# func2 = lambda x:x["name"] 
# #  Use sorted() to sort employees by salary in descending order.
# result = sorted(map(func1,employees filter(func2,employees),key = lambda x:-x[salary]))

# numbers = [10, 45, 20, 80, 60, 35]
# result =  lambda x:sorted(x)[-1]


# print(result(numbers))

#sort by salary
# employees = [
#     {"name": "John", "salary": 50000},
#     {"name": "Alex", "salary": 30000},
#     {"name": "Sam", "salary": 70000}
# ]
# new = sorted(employees,key = lambda x:-x["salary"])
# print(new)



# words = ["banana", "kiwi", "apple"]

# new = sorted(words,key = lambda x:-len(x))
# print(new)

# names = ["ravi", "anu"]
# new = list(map(lambda x:x.upper(),names))
# print(new)

# marks = [20, 50, 34, 80]
# new = list(filter(lambda x:x>=35,marks))
# print(new)

functions = []

for i in range(3):
    functions.append(lambda: i)
for func in functions:
    print(func())    

