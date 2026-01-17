mylist = [12,34,2,5,7]

for i in range(0, len(mylist)):
    for j in range(i,len(mylist)):
        if mylist[i] < mylist[j]:
            mylist[i], mylist[j] = mylist[j], mylist[i]

print(mylist)


mylist = [90,8,76,34,12]


for i in range(0,len(mylist)):
    for j in range(i,len(mylist)):
        if mylist[i] < mylist[j]:
            mylist[i], mylist[j] = mylist[j], mylist[i]

print(mylist)



mylist = [9,70,19,56,4]

mylist.sort(reverse = True)

print(mylist)

print(mylist.sort(reverse = False))


mylist = [4,12,35,97,8]

for i in range(0,len(mylist)):
    minElement = 100000000
    minLocation = -1 
    for j in range(i,len(mylist)):
        if minElement > mylist[j]:
            minElement = mylist[j]
            minLocation = j
            mylist[i], mylist[j] = mylist[j], mylist[i]

print(mylist)

