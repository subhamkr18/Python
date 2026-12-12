import sys
name="Subham"
age=20
gender="Male"
is_Student=True

# Type- it will print the type of variable
print(type(name))

print(type(age))

print(type(is_Student))

# python tipycally uses (64 bit IEEE 754 notation )
print(sys.float_info.max)

#float practice 
price = 50_000.0
marks= 89.5
small= 3.2e-5
large= 6.1e23

print(price)
print(marks)
print(small)
print(large)

#adding two floats manualy is not equal to the direct value ex- 0.1+0.3 is not == 0.3 due to float precision
marks = 0.12 + 0.23
print(marks) # 0.35

marks_new = round(marks,3)
print(format(marks, ".17f"))
print(marks_new)

# Boolean Datatype
# True , False

print(age>18) # True if age >18 else False