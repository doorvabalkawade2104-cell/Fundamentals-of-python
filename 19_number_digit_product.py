# 19. Product of digits
# Example: 234 → \(2 \times 3 \times 4=24\).
n = int(input("Enter a number: "))
product = 1

if n == 0:
    product = 0
else:
    n = abs(n)

    while n > 0:
        digit = n % 10
        product *= digit
        n //= 10

print("Product:", product)