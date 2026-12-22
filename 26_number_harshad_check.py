# 27. Check whether a number is a Harshad number
# A Harshad number is divisible by the sum of its digits.

# Example: 18 → digit sum is 9, and 18 % 9 == 0.
n = int(input("Enter a number: "))
temp = n
total = 0

while temp > 0:
    total += temp % 10
    temp //= 10

if n > 0 and n % total == 0:
    print("Harshad number")
else:
    print("Not Harshad")