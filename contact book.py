
contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")

    contacts[name] = phone
    print("Contact added successfully!")

def display_contacts():
    if not contacts:
        print("Contact list is empty!")
        return

    print("\n--- Contact List ---")
    for name, phone in contacts.items():
        print(name, ":", phone)

def search_contact():
    name = input("Enter name to search: ")

    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name])
    else:
        print("Contact not found!")

def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found!")

# Recursive menu function
def menu():
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Display Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        display_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Thank you!")
        return
    else:
        print("Invalid choice!")

    # Recursive call
    menu()

menu()
