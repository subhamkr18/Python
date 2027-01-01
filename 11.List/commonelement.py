# Program to Find Common Elements Between Two Lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = []
#loop to find common element
for i in list1:
    if i in list2:
        common.append(i)

print("Common elements:", common)
