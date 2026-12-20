ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:
    if character.isalpha():
        first_letter: str = "A"
        if not character.isupper():
            first_letter = "a"

        position: int = ord(character) - ord(first_letter)
        shifted: int = (position + key) % ALPHABET_SIZE
        return chr(ord(first_letter) + shifted)
    return character

def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    return ciphertext

def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)

# Read the message and the key
message: str = input("Message: ")
key: int = int(input("Key: "))

# Encrypt and show the ciphertext
ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

# Decrypt it again and show the plaintext
plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

# Check the plaintext matches the message
assert plaintext == message
