# Password Generator - CODSOFT Task 4
import random
import string

def generate_password(length):
    if length < 4:
        return "Password length must be at least 4 characters!"

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_chars = letters + digits + symbols

    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    password += random.choices(all_chars, k=length - 3)
    random.shuffle(password)

    return ''.join(password)

def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Enter desired password length: "))
        print("Generated Password:", generate_password(length))
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
