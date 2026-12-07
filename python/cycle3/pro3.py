colorlist1 = input("enter colors").split()
colorlist2 = input("enter colors").split()
print("colorlist 1 after removal: ")
for col in colorlist1:
	if col not in colorlist2:
		print(col)

