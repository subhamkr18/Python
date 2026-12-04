#lambda function to caculate factorial
factorial = lambda n, f: 1 if n <= 1 else n * f(n - 1, f)

num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print(f"Factorial of {num} is: {factorial(num, factorial)}")