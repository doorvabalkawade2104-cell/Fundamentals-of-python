# 28. Find the GCD (HCF) of two numbers
# The GCD is the greatest number that divides both numbers exactly.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD:", abs(a))