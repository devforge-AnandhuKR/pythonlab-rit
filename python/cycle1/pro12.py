n=int(input("Enter a no:"))
sum=0
while(n!=0):
        digit=n%10
        sum=sum+digit
        n=n//10
print("The sum of entered number is",sum)
