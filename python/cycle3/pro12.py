text = input("Enter a line of text: ")

words = text.split()

freq = {}

for i in words:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print("Word frequency:", freq)
