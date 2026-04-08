def encrypt(text,s): 
    result="" 
 
    for i in range(len(text)): 
        char=text[i] 
 
        if (char.isupper()): 
            result+=chr((ord(char)+s-65)%26+65) 
 
        else: 
            result+=chr((ord(char)+s-97)%26+97) 
 
    return result 
 
text=input("Enter the plain text to convert ceaser cipher:") 
s=5 
print("Text:"+text) 
print("Shift:"+str(s)) 
print("Cipher:"+encrypt(text,s)) 
 
 
def decrypt(text,s): 
    result="" 
    for i in range(len(text)): 
        char=text[i] 
        if(char.isupper()): 
            result+=chr((ord(char)+s-65)%26+65) 
        else: 
            result+=chr((ord(char)+s-97)%26+97) 
    return result 
text=input("Enter the ceaser cipher to convert plain text:") 
s=26-5 
print("Texet:"+text) 
print("Shift:"+str(s)) 
print("Cipher:"+decrypt(text,s))