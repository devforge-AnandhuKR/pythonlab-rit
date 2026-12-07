str1 = input("Enter a string: ")

freq = {}

for i in str1:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print("Original dictionary:", freq)

asc = dict(sorted(freq.items()))

print("Ascending order:", asc)

desc = dict(sorted(freq.items(), reverse=True))

print("Descending order:", desc)
