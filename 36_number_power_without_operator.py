# 37. Calculate a number raised to a power without using **
base = int(input("Enter base: "))
power = int(input("Enter power: "))
result = 1

for i in range(power):
    result *= base

print("Result:", result)