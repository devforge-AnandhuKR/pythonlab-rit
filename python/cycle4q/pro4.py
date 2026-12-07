square = lambda s: s * s
rectangle = lambda l, b: l * b
triangle = lambda b, h: 0.5 * b * h

s = float(input("Enter side of square: "))
print("Area of square:", square(s))

l = float(input("Enter length of rectangle: "))
b = float(input("Enter breadth of rectangle: "))
print("Area of rectangle:", rectangle(l, b))

b = float(input("Enter base of triangle: "))
h = float(input("Enter height of triangle: "))
print("Area of triangle:", triangle(b, h))
