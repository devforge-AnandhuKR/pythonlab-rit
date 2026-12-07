n=int(input("Enter a number to check"))
a=n
arm=0
while a!=0:
        r=a%10
        arm=(r*r*r)*1+arm
        a=a//10
if arm==n:
        print("The number is Armstrong")
else:
        print("The number is not Armstrong")

