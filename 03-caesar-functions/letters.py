def count_letters(message: str) -> int:
    count: int = 0
    for character in message:
        if character.isalpha():
            count += 1
    return count


# Read the message
message: str = input("Message: ")

# Show how many letters it has
print("Letters:", count_letters(message))
