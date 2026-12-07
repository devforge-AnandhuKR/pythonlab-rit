n=int(input("Enter the number:"))
if n<2:
	print("not prime")
else:
	for i in range(2,n):
		if n%i==0:
			print("not a prime")
			break
		else:
			print("is a prime")
