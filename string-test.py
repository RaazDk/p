import string

d = "Quick brown fox, jump over the lazy Dog."
if any( c in string.punctuation for c in d):
    print("Punc")
else:
    print("No punct")