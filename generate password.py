import random
import string

# Step 1: Ask user for password length
length = int(input("Enter the password length: "))

# Step 2: Create character list
letters = string.ascii_letters      # a-z A-Z
digits = string.digits              # 0-9
symbols = string.punctuation        # !@#$%^&*

all_characters = letters + digits + symbols

# Step 3: Generate password
password = ""
for i in range(length):
    password += random.choice(all_characters)

# Step 4: Display password
print("Generated Password:", password)