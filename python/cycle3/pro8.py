numbers =  list(map(int, input("Enter first list: ").split()))

positive = [x for x in numbers if x > 0]

print("Positive numbers:", positive)



n = int(input("Enter N: "))

squares = [x*x for x in range(1, n+1)]

print("Squares:", squares)


word = input("Enter a word: ")

vowels = [ch for ch in word if ch.lower() in 'aeiou']

print("Vowels:", vowels)


word = input("Enter a word: ")

ordinal = [ord(ch) for ch in word]

print("Ordinal values:", ordinal)
