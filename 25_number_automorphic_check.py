# 26. Check whether a number is an automorphic number
# A number is automorphic if its square ends with the number itself.

# Example: \(25^2=625\), which ends in 25
n = int(input("Enter a number: "))

if str(n * n).endswith(str(n)):
    print("Automorphic number")
else:
    print("Not automorphic")