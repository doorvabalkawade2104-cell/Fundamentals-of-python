# 20. Find the first and last digit
# For 4827, the first digit is 4 and the last digit is 7.
n = abs(int(input("Enter a number: ")))

last = n % 10

while n >= 10:
    n //= 10

first = n

print("First digit:", first)
print("Last digit:", last)