import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password

print("===== Password Generator =====")

while True:
    try:
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Length must be greater than 0.")
            continue

        password = generate_password(length)

        print(f"\nGenerated Password:\n{password}")

        again = input("\nGenerate another password? (y/n): ").lower()

        if again != "y":
            print("Goodbye!")
            break

    except ValueError:
        print("Please enter a valid number.")