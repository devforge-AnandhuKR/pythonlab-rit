def add_all(*numbers):
    """Returns the sum of any number of integer arguments."""
    total = 0
    for num in numbers:
        total += num
    return total


print("Sum:", add_all(1, 2, 3))
print("Sum:", add_all(10, 20, 30, 40, 50))
print("Docstring:", add_all.__doc__)
