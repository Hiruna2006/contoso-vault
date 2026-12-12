ALPHABET_SIZE: int = 26

# Read the message and the key
message: str = input("Message: ")
key: int = int(input("Key: "))


def shift_char(character: str, key: int) -> str:
    if "A" <= character <= "Z" or "a" <= character <= "z":
        # Capital letters
        first_letter: str = "A" 
        last_letter: str = "Z"
        if character >= "a":
            # Lowercase letters
            first_letter = "a" 
            last_letter = "z"

        shifted: int = ord(character) + key
        if shifted > ord(last_letter):
            shifted -= ALPHABET_SIZE
        if shifted < ord(first_letter):
            shifted += ALPHABET_SIZE

        return chr(shifted)
    return character


def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)   


# Encrypt and show the ciphertext
ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)


# Decrypt it again and show the plaintext
plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)


# Check the plaintext matches the message
assert plaintext == message