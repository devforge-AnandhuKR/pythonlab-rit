s = input("Enter a string: ")

for ch in s:
    if s.find(ch) == s.index(ch):
        print(ch, ":", s.count(ch))

