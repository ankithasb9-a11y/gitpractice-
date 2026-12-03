# create a frozen set containing 5 numbers check for even number exists
# create a multiplication table

number = frozenset([10,15,20,25,30])
for i in number:
    if i%2==0:
        print("even number exists")
        break 
else:
    print("even number doesnot exists")       

num = 1
for i in range(1,11):
    for j in range(1,11):
        print(i,"X",j,"=",i*j)



        