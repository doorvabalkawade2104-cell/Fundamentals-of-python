# 29. Find the LCM of two numbers
# The LCM is the smallest positive number divisible by both numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

x = abs(a)
y = abs(b)

while y != 0:
    x, y = y, x % y

if a == 0 or b == 0:
    lcm = 0
else:
    lcm = abs(a * b) // x

print("LCM:", lcm)