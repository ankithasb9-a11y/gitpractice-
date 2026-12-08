# how to open a file
file = open("new.txt","r")
print(file.read())

# read mode
file = open("new.txt","r")
data = file.read()
print(data)
file.close()

# write mode
file = open("new.txt","w")
file.write("hello python")
file.close()

# append mode
file = open("new.txt","a")
file.write("\n welcome to python")
file.close()

# creation mode
file = open("new1.txt","x")
file.write("i am learning python")
file.close()

# read and write mode
file = open("new1.txt","r+")
data = file.read()
print(data)
file.write("\npython")
file.close()

# write and read mode
file = open("new1.txt","w+")
file.write("hello python")
file.seek(0)
print(file.read())
file.close()

# append and read mode
file = open("new1.txt","a+")
file.write("\n welcome")
file.seek(0)
print(file.read())
file.close()


# file reading methods
# read()
file = open("new.txt","r")
data = file.read()
print(data)
file.close()

# read(size)
file = open("new.txt","r")
data = file.read(5)
print(data)
file.close()

# readline()
file = open("new.txt","r")
print(file.readline())
print(file.readline())
file.close()

# readlines()
file = open("new.txt","r")
data = file.readline()
print(data)
file.close()

# file writing methods
# write()
file = open("new.txt","w")
file.write("hello")
file.write("python")
file.close()


# writelines()
file = open("new.txt","w")
data = ["python\n","java\n","SQL\n"]
file.writelines(data)
file.close()

# close a file
file = open("new.txt","r")
data = file.read()
print(data)
file.close()

file = open("new.txt","r")
print(file.closed)
file.close()
print(file.closed)

# with statements
with open("new.txt","r")as file:
    data = file.read()
    print(data)


#file existing checking
import os
if os.path.exists("new.txt"):
    print("file exist")
else:
    print("file does not exist")

#create new file and delete it
file = open("n1.txt","w")
file.write("hello")
file.close()


import os
os.remove("n1.txt")

#remane a file
import os
os.rename("new.py","new2.py")

#to get current working directory
import os
print(os.getcwd())


#programs
#write data into a file
file = open("new.txt","w")
file.write("hello python")
file.close()
print("data written successfully")

# read data from a file
file = open("new.txt","r")
data = file.read()
print(data)
file.close()

# append data into a file
file = open("new.txt","a")
file.write("\n welcome to python")
file.close()
print("data is added successfully")

# count the number of words in a file
file = open("new.txt","r")
data = file.read()
words = data.split()
count = len(words)
print("total words:",count)
file.close()

# count the numbers of lines in a files
file = open("new.txt","r")
data = file.readlines()
count = len(data)
print("total lines:",count)
file.close()

# count the number of character in a file
file = open("new.txt","r")
data = file.read()
count = len(data)
print("total character:",count)
file.close()

# count the frequency of each word using a dictionary
file = open("new.txt","r")
data = file.read()
words = data.split()
count = {}
for i in words:
    if i in count:
        count[i]+=1
    else:
        count[i]=1
print(count)
file.close()    

# count vowels in a file
file = open("new.txt","r")
data = file.read()
count = 0
for i in data:
    if i.lower() in "aeiou":
        count += 1
print(count)
file.close()        

# count the uppercase and lowercase
file = open("new.txt","r")
data = file.read()
upper = 0
lower = 0
for i in data:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1
print("uppercase:",upper)
print("lowercase:",lower)
file.close()  


# find the longest word in the file
file = open("new.txt","r")
data = file.read()
words = data.split()
longest = " "
for i in words:
    if len(i) > len(longest):
        longest = i
print("longest words:",longest)  
file.close()  


          









