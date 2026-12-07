numbers = list(map(int, input("Enter first list: ").split()))

total = 0

for num in numbers:
    total += num

print("Sum of list items:", total)
