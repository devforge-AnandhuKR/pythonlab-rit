
f = open("go.txt", "r")


lines = []


for line in f:
    lines.append(line.strip())

f.close()


print("Contents of the file:")
print(lines)
