from Crypto.Cipher import DES 
 
def pad(text): 
    # add padding to the input text to ensure it's a multiple of 8 bytes 
    while len(text) % 8 != 0: 
        text += b' ' 
    return text 
 
def encrypt(key, plaintext): 
    cipher = DES.new(key, DES.MODE_ECB) 
    padded_text = pad(plaintext) 
    ciphertext = cipher.encrypt(padded_text) 
    return ciphertext 
 
def decrypt(key, ciphertext): 
    cipher = DES.new(key, DES.MODE_ECB) 
    padded_text = cipher.decrypt(ciphertext) 
    plaintext = padded_text.rstrip(b' ') 
    return plaintext 
 
# example usage 
key = b'secretke' 
plaintext = b'This is a secret message.' 
ciphertext = encrypt(key, plaintext) 
decrypted_text = decrypt(key, ciphertext) 
 
print('Plaintext:', plaintext) 
print('Ciphertext:', ciphertext) 
print('Decrypted text:', decrypted_text)
