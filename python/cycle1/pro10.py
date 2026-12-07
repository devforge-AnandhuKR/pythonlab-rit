n=int(input("Enter the limit"))
print("Fibonacci Series:")
a=0
b=1
while(n!=0):
	print(a,end="")
	a,b=b,a+b
	n-=1
