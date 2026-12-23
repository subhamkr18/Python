li=[1,2,3,4,5]

print(li)

print("after square of each element")
li2=[]
for x in li:
    li2.append(x**2)

print(li2)

#searching in list
for i in li:
    if i==4:
        print(i)