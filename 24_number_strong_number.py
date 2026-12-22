# 25. Check whether a number is a strong number
# A strong number equals the sum of the factorials of its digits.

# Example: 145 → \(1!+4!+5!=145\).

n = int(input("Enter a number: "))
temp = n
total = 0

while temp > 0:
    digit = temp % 10
    fact = 1

    for i in range(1, digit + 1):
        fact *= i

    total += fact
    temp //= 10

if n >= 0 and total == n:
    print("Strong number")
else:
    print("Not strong")