# Vernam Cipher (Manual Input)

def generate_key(message, key):
    key = list(key)
    for i in range(len(message) - len(key)):
        key.append(key[i % len(key)])
    return "".join(key)

def encrypt(message, key):
    cipher = ""
    for i in range(len(message)):
        cipher += chr(ord(message[i]) ^ ord(key[i]))
    return cipher

def decrypt(cipher, key):
    text = ""
    for i in range(len(cipher)):
        text += chr(ord(cipher[i]) ^ ord(key[i]))
    return text


# Manual input
message = input("Enter message: ")
key = input("Enter key: ")

final_key = generate_key(message, key)

cipher = encrypt(message, final_key)
decrypted = decrypt(cipher, final_key)

print("Encrypted (hex):", cipher.encode().hex())
print("Decrypted text :", decrypted)
