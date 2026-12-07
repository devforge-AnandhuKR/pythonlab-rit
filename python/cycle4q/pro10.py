def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f


def permutation(n, r):
    return factorial(n) // factorial(n - r)


def combination(n, r):
    return factorial(n) // (factorial(r) * factorial(n - r))


n = int(input("Enter n: "))
r = int(input("Enter r: "))
print("p(n, r) =", permutation(n, r))
print("c(n, r) =", combination(n, r))
