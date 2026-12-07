from graphics import rectangle,circle
from graphics.three_d_graphics import cuboid,sphere
l= int(input("enter the length:"))
b= int(input("enter the breadth"))
h= int(input("enter the heigth"))
r= int(input("enter the raduis"))

print(f"area of rectangle is {rectangle.area(l,b)}")
print(f"perimeter of rectangle is {rectangle.perimeter(l,b)}")
print(f"area of circle is {circle.area(r)}")
print(f"perimeter of circle is {circle.perimeter(r)}")
print(f"area of cuboid is {cuboid.area(l,b,h)}")
print(f"perimeter of cuboid is {cuboid.perimeter(l,b,h)}")
print(f"area of sphere is {sphere.area(r)}")
print(f"perimeter of sphere is {sphere.area(r)}")
