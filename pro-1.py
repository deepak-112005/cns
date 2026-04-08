def encryptDecrypt(inpString): 
    xorKey ='H'; 
    length = len (inpString); 
    for i in range (length): 
        inpString = (inpString[:i] + chr(ord(inpString[i]) ^ ord (xorKey)) + 
inpString[i + 1:]); 
        print(inpString[i], end = ""); 
    return inpString; 
if __name__ == '__main__': 
    sampleString = "hello world"; 
    print("encrypted string:", end = ""); 
    sampleString = encryptDecrypt(sampleString); 
    print("\n") 
 
    print("decrypted string: ", end = ""); 
    encryptDecrypt(sampleString); 