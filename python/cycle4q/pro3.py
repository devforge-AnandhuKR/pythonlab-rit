def is_prime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


n = int(input("Enter n: "))
count = 0
num = 1

while count < n:
    num += 1
    if is_prime(num):
        count += 1

print("The", n, "th prime number is", num)

