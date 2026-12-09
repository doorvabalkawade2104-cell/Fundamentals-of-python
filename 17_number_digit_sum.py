# 17. Sum of digits
# Example: 1234 → 1 + 2 + 3 + 4 = 10.
n = int(input("Enter a number: "))
total = 0

while n > 0:
    total += n % 10
    n //= 10

print("Sum:", total)