

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = abs(a)
y = abs(b)

while y != 0:
    temp = y
    y = x % y
    x = temp

print("GCD =", x)
