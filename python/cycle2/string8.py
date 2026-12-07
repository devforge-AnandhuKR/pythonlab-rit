n = int(input("Enter the limit: "))

count = 0

for i in range(2, n+1):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        count += 1
        if count % 2 != 0:
            print(i, end=" ")
