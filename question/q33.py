numbers = [10, 20, 10, 30, 20, 50, 80]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)


print("Original lists:", numbers)
print("After removing duplicates:" ,unique)        