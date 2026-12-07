start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

result = []

for num in range(start, end + 1):
    if 1000 <= num <= 9999:
        digits = str(num)

        if all(int(digit) % 2 == 0 for digit in digits):
            root = int(num ** 0.5)

            if root * root == num:
                result.append(num)

print("four-digit numbers:", result)
