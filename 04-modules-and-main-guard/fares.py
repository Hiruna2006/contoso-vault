def add_tax(fare: int) ->int:
    return fare + 100

print(__name__)

if __name__ == "__main__":
    print("Test fare:", add_tax(900))