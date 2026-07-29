import json
import os

FILE_NAME = "passwords.json"


def load_passwords():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except:
            return {}


def save_passwords(passwords):
    with open(FILE_NAME, "w") as file:
        json.dump(passwords, file, indent=4)


passwords = load_passwords()

while True:
    print("\n====== PASSWORD MANAGER ======")
    print("1. Add Password")
    print("2. Search Password")
    print("3. Show All")
    print("4. Delete Password")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        passwords[website] = {
            "username": username,
            "password": password
        }

        save_passwords(passwords)
        print("Password saved successfully!")

    elif choice == "2":
        website = input("Website: ")

        if website in passwords:
            print("\nUsername:", passwords[website]["username"])
            print("Password:", passwords[website]["password"])
        else:
            print("Website not found.")

    elif choice == "3":
        if len(passwords) == 0:
            print("No passwords saved.")
        else:
            print("\nSaved Websites:")
            for website in passwords:
                print("-", website)

    elif choice == "4":
        website = input("Website to delete: ")

        if website in passwords:
            del passwords[website]
            save_passwords(passwords)
            print("Deleted successfully!")
        else:
            print("Website not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
