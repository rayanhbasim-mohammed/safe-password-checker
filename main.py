# My first project - Safe Password Checker
# For Computer Science and Cybersecurity

print("Hello! I am Rayana - Safe Password Checker")

password = input("Enter a password to check (use an example, not your real one): ")

score = 0

if len(password) >= 8:
    score = score + 1
    print("Length: Good")
else:
    print("Length: Too short")

if any(char.isdigit() for char in password):
    score = score + 1
    print("Numbers: Good")
else:
    print("Numbers: Missing")

if any(char.isupper() for char in password):
    score = score + 1
    print("Capital letter: Good")
else:
    print("Capital letter: Missing")

if any(char in "!@#$%" for char in password):
    score = score + 1
    print("Special character: Good")
else:
    print("Special character: Missing")

print(f"Your score is: {score} / 4")

if score == 4:
    print("Strong - Excellent! Very safe")
elif score == 3:
    print("Good - Almost strong")
elif score == 2:
    print("Weak - Need stronger password")
else:
    print("Very weak - Change it")
