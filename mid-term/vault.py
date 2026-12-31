from caesar import decrypt, encrypt

def create_document(
    documents: list[dict],
    title: str,
    body: str,
    key: int,
) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document

# Check if key matches the document
def check_key(document: dict, key: int) -> bool:
    check: str = decrypt(document["check"], key)
    return check == "CONTOSO-VAULT" # Return True or False

# Find document by ID
def find_document(documents: list[dict], document_id: int) -> dict | None:
    for document in documents:
        if document["id"] == document_id:
            return document # Return found document
    return None # Return None if not found

if __name__ == "__main__":
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")
            # Read and validate key (1 to 25)
            while True:
                key: int = int(input("Key: "))
                if 1 <= key <= 25:
                    break
                print("Key must be from 1 to 25.")
            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")
        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")
        elif choice == "3":
            # Read a document
            number: int = int(input("Document number: "))
            document: dict | None = find_document(documents, number) # Search document
            if document is None:
                print("No such document") # Not found
            else:
                # Up to three tries
                for tries in range(3):
                    key: int = int(input("Key: "))
                    if check_key(document, key):
                        body: str = decrypt(document["body"], key) # Decrypt body
                        print(f"Body: {body}")
                        break
                    print("Wrong key.") # Wrong key
                else:
                    print("Too many attempts.") # After three wrong tries
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


 