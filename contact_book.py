import json
def display_menu():
  print("Contact Book Menu:")
  print("1. Add Contact")
  print("2. View Contact")
  print("3. Edit Contact")
  print("4. Delete Contact")
  print("5. List All Contacts")
  print("6. Exit")

def add_contact(contact_book):
  name = input("Enter name: ")
  phone = input("Enter phone: ")
  email = input("Enter email: ")
  address = input("Enter address: ")
  
  if name in contact_book:
    print("Contact already exists!")
  else:
    contact_book[name] = {
      "phone" : phone,
      "email" : email,
      "address" : address
    }
    print("Contact added successfully!")

def view_contact(contact_book):
  name = input("Enter name: ")
  
  if name in contact_book:
    contact = contact_book[name]
    print(f"Name: {name}")
    print(f"Phone: {contact['phone']}")
    print(f"Email: {contact['email']}")
    print(f"Address: {contact['address']}")
  else:
    print("Contact not found!")

def edit_contact(contact_book):
  name = input("Enter name: ")
  
  if name in contact_book:
    phone = input("Enter new phone: ")
    email = input("Enter new email: ")
    address = input("Enter new address: ")
    
    if phone != '':
      contact_book[name]['phone'] = phone
    if email != '':
      contact_book[name]['email'] = email
    if address != '':
      contact_book[name]['address'] = address
    print("Contact updated successfully!")
  else:
    print("Contact not found!")

def delete_contact(contact_book):
  name = input("Enter name: ")
  
  if name in contact_book:
    del contact_book[name]
    print("Contact deleted successfully!")
  else:
    print("Contact not found!")

def list_all_contacts(contact_book):
  if contact_book == {}:
    print("No contacts available.")
  else:
    for name, details in contact_book.items():
      print(f"Name: {name}")
      print(f"Phone: {details['phone']}")
      print(f"Email: {details['email']}")
      print(f"Address: {details['address']}")
      print()

def load_contacts():
  try:
    with open ("contacts.json") as file:
      return json.load(file)
  except FileNotFoundError:
    return {}

def save_contacts(contact_book):
  with open("contacts.json","w") as file:
    json.dump(contact_book, file)

contact_book = load_contacts()

while True:
  display_menu()
  choice = input("Enter your choice (1-6): ")
  
  if choice == '1':
    add_contact(contact_book)
  elif choice == '2':
    view_contact(contact_book)
  elif choice == '3':
    edit_contact(contact_book)
  elif choice == '4':
    delete_contact(contact_book)
  elif choice == '5':
    list_all_contacts(contact_book)
  elif choice == '6':
    break
  else:
    print("Invalid choice. Please try again.")
  if choice in ('1', '3', '4'):
    save_contacts(contact_book)
