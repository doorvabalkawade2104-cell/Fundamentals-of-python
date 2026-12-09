# 18. Count the digits in a number
n = int(input("Enter a number: "))
count = 0

if n == 0:
    count = 1
else:
    n = abs(n)

    while n > 0:
        count += 1
        n //= 10

print("Digits:", count)