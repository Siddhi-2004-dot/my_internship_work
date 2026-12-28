password = input("Enter your password: ")

if len(password) < 8:
    print("Weak Password")

elif not any(char.isupper() for char in password):
    print("Add an uppercase letter")

elif not any(char.islower() for char in password):
    print("Add a lowercase letter")

elif not any(char.isdigit() for char in password):
    print("Add a number")

elif password.isalnum():
    print("Add a special character")

else:
    print("Strong Password")