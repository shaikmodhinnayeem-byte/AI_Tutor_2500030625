word = input("Enter a word: ") or "Python"

print("Word:", word)
print("Length of the word:", len(word))

characters = list(word)
print("Characters in the given word:", characters)
pairs = list(zip(characters, range(len(characters))))
print("Adjacent pairs:", pairs)