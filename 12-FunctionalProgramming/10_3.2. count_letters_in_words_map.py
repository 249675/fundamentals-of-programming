# For the text "I completely agree with you", write a program that calculates
# and displays the number of letters in each word. Use map() and an anonymous
# function to calculate the number of letters.

# Tekst, z którego obliczamy długość każdego słowa.
sentence = "I completely agree with you"

# split() dzieli tekst na listę słów, a map() oblicza długość każdego słowa.
result = list(map(lambda word: len(word), sentence.split()))

print(f"Text: {sentence}")
print(f"No. of letters in words: {result}")
