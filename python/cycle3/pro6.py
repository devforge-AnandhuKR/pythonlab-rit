numbers=list(map(int, input("Enter integers separated by spaces: ").split()))

new_list = []

for num in numbers:
    if num % 2 != 0:
        new_list.append(num)

print("Original list:", numbers)
print("List after removing even numbers:", new_list)
