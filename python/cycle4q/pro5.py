power = lambda x: 2 ** x

n = int(input("Enter number of terms: "))
for i in range(n):
    print("2 ^", i, "=", power(i))
