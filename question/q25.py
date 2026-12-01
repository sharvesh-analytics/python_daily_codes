
num = int(input("Enter a number: "))

original = num
temp = abs(num)

digits = len(str(temp))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if num >= 0 and total == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
