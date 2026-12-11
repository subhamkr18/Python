score =100
score1=100

# if two variable have same value then it will we stored at same labe
# means both will have same id

print(id(score))
print(id(score1))

# if we change score1 value then its id will also change
score1 = score1 + 1
print(id(score))
print(id(score1))

# id- it will print the id (lable) where the variable is stored

# is - if both contain same value or id then it will give True otherwise False
print(score is score1)
