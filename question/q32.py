
numbers = [10, 25, 5, 40, 15, 30]

numbers = list(set(numbers))
numbers.sort()

if len(numbers) >= 2:
    print("Second largest:", numbers[-2])
else:
    print("Second largest does not exist")
