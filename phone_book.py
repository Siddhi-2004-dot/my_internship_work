# Phone Book using Dictionary

phone_book = {
    "Rahul": "9876543210",
    "Priya": "9876543211",
    "Amit": "9876543212",
    "Sneha": "9876543213"
}

# Display phone book
print("Phone Book:")
for name, number in phone_book.items():
    print(name, ":", number)

# Search for a contact
search_name = input("\nEnter name to search: ")

if search_name in phone_book:
    print("Phone Number:", phone_book[search_name])
else:
    print("Contact not found!")

# Add a new contact
new_name = input("\nEnter new contact name: ")
new_number = int(input("Enter phone number: "))

phone_book[new_name] = new_number

print("\nUpdated Phone Book:")
for name, number in phone_book.items():
    print(name, ":", number)