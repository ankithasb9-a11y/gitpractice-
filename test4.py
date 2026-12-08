#write a program to read text file and count how many times each word occur
f = open("new.txt","r") 
data = f.read() 
words = data.split() 
count = {}
for i in words:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for word,occurance in count.items():
    print(word,":",occurance)
f.close()    



