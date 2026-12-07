n = int(input("enter how many marks: "))
marks = []
for i in range(n):
	mark = int(input(f"enter mark {i+1}"))
	marks.append(mark)
print(f"highest mark is {max(marks)}")
print(f"lowest mark is {min(marks)}")
print(f"average is {sum(marks)/len(marks)}")

new_mark = int(input("enter the new mark: "))
marks.append(new_mark)
print(f"new list after adding-- {marks}")
rem_mark = int(input("enter mark to remove: "))
marks.remove(rem_mark)
print(f"list after removal {marks}")
