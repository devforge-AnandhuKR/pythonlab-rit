str1 = input("Enter the 1st a string: ")

freq = {}

for i in str1:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

str2 = input("Enter the 2nd  a string: ")

frequ = {}

for i in str2:
    if i in frequ:
        frequ[i] += 1
    else:
        frequ[i] = 1

print("Original dictionary:", freq)
print("Original dictionary:", frequ)

freq.update(frequ)

print("Merged dictionary:", freq)
