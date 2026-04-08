import string

letters = string.ascii_letters
key = 4

def transform(text, shift):
    return "".join(
        letters[(letters.index(c) + shift) % len(letters)] if c in letters else c
        for c in text
    )

plain = input("Enter text: ")

cipher = transform(plain, key)
print("Cipher text:", cipher)

decrypted = transform(cipher, -key)
print("Recovered text:", decrypted)
