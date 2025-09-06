import random
import string

def generate_password(length):
    # Define characters (letters + digits + punctuation)
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly choose characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("--- PASSWORD GENERATOR ---")

# Take user input
length = int(input("Enter the desired password length: "))

if length < 4:
    print("❌ Password length should be at least 4 for better security.")
else:
    password = generate_password(length)
    print(f"✅ Generated Password: {password}")