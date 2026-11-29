# Password Strength Analyzer
# A simple beginner program. Run it with: python3 password_analyzer.py

# Ask the user to type a password.
password = input("Enter a password to check: ")

# Start at 0 points. We add 1 point for each good thing we find.
score = 0
# Common passwords that people use too often:
common = ["password", "123456", "qwerty", "abc123", "letmein",
          "welcome", "iloveyou", "admin", "monkey", "password1"]

# Check 1: at least 8 characters, plus a bonus point for 12 or more.
if len(password) >= 8:
    score = score + 1
else:
    print("Suggestion: Use at least 8 characters.")
if len(password) >= 12:
    score = score + 1
# Check 2: does it have a lowercase letter (a-z)?
has_lower = False
for character in password:
    if character.islower():
        has_lower = True
if has_lower:
    score = score + 1
else:
    print("Suggestion: Add a lowercase letter (a-z).")
# Check 3: does it have an uppercase letter (A-Z)?
has_upper = False
for character in password:
    if character.isupper():
        has_upper = True
if has_upper:
    score = score + 1
else:
    print("Suggestion: Add an uppercase letter (A-Z).")
# Check 4: does it have a number (0-9)?
has_number = False
for character in password:
    if character.isdigit():
        has_number = True
if has_number:
    score = score + 1
else:
    print("Suggestion: Add a number (0-9).")
# Check 5: does it have a symbol, like ! or @?
has_symbol = False
for character in password:
    if not character.isalnum():
        has_symbol = True
if has_symbol:
    score = score + 1
else:
    print("Suggestion: Add a symbol, like ! @ # or $.")
# Check 6: is this a common, easy-to-guess password?
if password.lower() in common:
    score = 0
    print("Suggestion: Do not use a common password like 'password' or '123456'.")

# Print the score and a simple rating: Weak, Medium, or Strong.
print("")
print("Score:", score, "out of 6")
if score <= 2:
    print("Rating: Weak")
elif score <= 4:
    print("Rating: Medium")
else:
    print("Rating: Strong")
