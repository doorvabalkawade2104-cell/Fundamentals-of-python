# 23. Check whether a number is a perfect number
# A perfect number equals the sum of its positive factors excluding itself.

# Example: 6 → \(1+2+3=6\).
n = int(input("Enter a number: "))
total = 0

for i in range(1, n):
    if n % i == 0:
        total += i

if n > 0 and total == n:
    print("Perfect number")
else:
    print("Not perfect")