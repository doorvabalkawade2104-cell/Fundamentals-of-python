# 21. Count even and odd digits
n = abs(int(input("Enter a number: ")))
even = 0
odd = 0

if n == 0:
    even = 1

while n > 0:
    digit = n % 10

    if digit % 2 == 0:
        even += 1
    else:
        odd += 1

    n //= 10

print("Even digits:", even)
print("Odd digits:", odd)