def count_letters(message: str) -> int:
    # Count the letters in the message
    count: int = 0
    for character in message:
        if "A" <= character <= "Z" or "a" <= character <= "z":
            count += 1
    return count


# Read the message
message: str = input("Message: ")

# Show how many letters it has
print("Letters:", count_letters(message))