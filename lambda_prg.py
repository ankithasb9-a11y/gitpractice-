# A lambda that returns "Adult" or "Minor" from an age.

# age=lambda age: "adult" if age>18 else "minor"
# print(age(19))

# Sort [("pen", 10), ("bag", 1500), ("book", 250)] by price, descending.
# new = [("pen", 10), ("bag", 1500), ("book", 250)]
# arrange=list(sorted(new,key = lambda x:x[1],reverse=True))
# print(arrange)






# Find the student with the highest marks in [("A", 70), ("B", 90)] using max.
marks=[("A", 70), ("B", 90)]
marks_max = max(sorted(marks,key=lambda x:x[1]))
print(marks_max)