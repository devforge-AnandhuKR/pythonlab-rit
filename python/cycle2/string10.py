n = int(input("Enter the upper limit: "))

for i in range(1, n+1):
    temp = i
    sum = 0

    while temp > 0:
        digit = temp % 10
        sum = sum + digit
        temp = temp // 10

    if sum > 1:
        for j in range(2, sum):
            if sum % j == 0:
                break
        else:
            print(i, ":", sum)
