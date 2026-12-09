# 15. Check whether a number is a palindrome
# A palindrome reads the same forward and backward. Example: 121, 1331.
n = int(input("Enter a number: "))
temp = n
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if reverse == n:
    print("Palindrome")
else:
    print("Not palindrome")