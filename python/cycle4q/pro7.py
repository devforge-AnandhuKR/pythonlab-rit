def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f


n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += (i ** i) / factorial(i)

print("Sum of the series:", total)
