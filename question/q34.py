
numbers = [10,20,30,10,40,20,33]

frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i]+1

    else:
        frequency[i] = 1

print("frequency:", frequency)            