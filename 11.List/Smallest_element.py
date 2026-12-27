numbers = [45, 12, 67, 3, 89, 21]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number is:", smallest)
