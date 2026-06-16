import random
import string

print("=" * 40)
print("      ADVANCED PASSWORD GENERATOR")
print("=" * 40)

while True:
    try:
        length = int(input("\nEnter password length (minimum 4): "))

        if length < 4:
            print("Password length must be at least 4!")
            continue

        break

    except ValueError:
        print("Please enter a valid number!")

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

password = [
    random.choice(lowercase),
    random.choice(uppercase),
    random.choice(digits),
    random.choice(symbols)
]

all_characters = lowercase + uppercase + digits + symbols

for i in range(length - 4):
    password.append(random.choice(all_characters))

random.shuffle(password)

final_password = "".join(password)

print("\nGenerated Password:")
print(final_password)

if length < 8:
    strength = "Weak"
elif length < 12:
    strength = "Medium"
else:
    strength = "Strong"

print("Password Strength:", strength)

print("\nThank you for using Password Generator!")