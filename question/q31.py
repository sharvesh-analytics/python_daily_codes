
numbers = [13, 44, 54, 32,99, 23]

largest = float('-inf')
second_largest = float('-inf')

for i in numbers:

    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i!=largest:
        second_largest = i

if second_largest == float('-inf'):
    print("second largest number doest not exist")

else:
    print("Largest number:", largest)
    print("second largest number:", second_largest)                