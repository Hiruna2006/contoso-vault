ALPHABET_SIZE = 26

message: str = input("Message: ")
key: int = int(input("Key: "))


ciphertext: str = ""

# Encription loop
for character in message:
    if "A" <= character <= "Z": # Uppercase Encription
        shifted: int = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    elif "a" <= character <= "z": # Lowercase Encription
        shifted: int = ord(character) + key
        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)    
    else:
        ciphertext += character
        
print("Ciphertext: ",ciphertext)

plaintext: str = ""        

# Decryption loop
for character in ciphertext:
    if "A" <= character <= "Z": # Uppercase Decryption
        shifted: int = ord(character) - key
        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    elif "a" <= character <= "z": # Lowercase Decryption
        shifted: int = ord(character) - key
        if shifted < ord("a"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    else:
        plaintext += character
        
print("Plaintext: ",plaintext)

# Check if the decrypted text matches the original message
assert message == plaintext, "The encryption-decryption loop doesn't close."