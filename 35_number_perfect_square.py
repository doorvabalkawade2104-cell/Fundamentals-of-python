# 36. Check whether a number is a perfect square
n = int(input("Enter a number: "))
i = 0

while i * i < n:
    i += 1

if n >= 0 and i * i == n:
    print("Perfect square")
else:
    print("Not a perfect square")