def hill_cipher(msg, key):
    # Create key matrix
    key_mat = [[ord(key[i*3+j]) % 65 for j in range(3)] for i in range(3)]
    
    # Message vector
    msg_vec = [ord(c) % 65 for c in msg]
    
    # Encryption
    cipher = []
    for i in range(3):
        val = sum(key_mat[i][j] * msg_vec[j] for j in range(3)) % 26
        cipher.append(chr(val + 65))
    
    print("Ciphertext:", "".join(cipher))


# Input
msg = input("Enter text: ")
key = input("Enter key: ")

hill_cipher(msg, key)