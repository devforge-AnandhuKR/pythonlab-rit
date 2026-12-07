import math
a=float(input("Enter a no"))
b=float(input("Enter a no"))
c=float(input("Enter a no"))
d=b*b-4*a*c
if d>0:
        x1=(-b+math.sqrt(d)/2*a)
        x2=(-b-math.sqrt(d)/2*a)
        print("The roots are:",x1,"and",x2)
elif d==0:
        x=-b/(2*a)
        print("The roots are",x)
else:
        print("no real roots")
