# 22. Find the largest digit in a number
#For 5824, output is 8.
n = abs(int(input("Enter a number: ")))
largest = 0

while n > 0:
    digit = n % 10

    if digit > largest:
        largest = digit

    n //= 10

print("Largest digit:", largest)

n = abs(int(input("Enter a number: ")))
smallest = 9

if n == 0:
    smallest = 0

while n > 0:
    digit = n % 10

    if digit < smallest:
        smallest = digit

    n //= 10

print("Smallest digit:", smallest)