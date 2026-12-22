# 40. Convert decimal to binary without using bin()
n = int(input("Enter a number: "))
binary = ""

if n == 0:
    binary = "0"
else:
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n //= 2

print("Binary:", binary)