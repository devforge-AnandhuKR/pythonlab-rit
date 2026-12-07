import palindrome as p

string = input("enter the string:")
longest = ""

for i in range(len(string)):
	for j in range(i + 1 , len(string)+1):
		sub = string[i:j]
		if(p.palindrome(sub)):
			if(len(sub) > len(longest)):
				longest = sub
print(f"longest sub string is {longest}")


