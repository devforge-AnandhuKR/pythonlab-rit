n=int(input("Enter a number"))
a=n
rev=0
while a!=0:
        r=a%10
        rev=(rev*10)+r
        a=a//10
if rev==n:
        print("The no is palindrome")
else:
        print("The no is not palindrome")
