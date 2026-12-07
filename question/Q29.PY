numbers = [10, 33, 24, 87,55]

maximum = numbers[0]
minimum = numbers[0]

for i in numbers:

    if i > maximum:
        maximum = i

    if i < minimum:
        minimum = i    


print("Maximum:", maximum)
print("Minimum:", minimum)        
