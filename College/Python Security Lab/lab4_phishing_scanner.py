keywords = [
    "urgent",
    "verify account",
    "click here",
    "password",
    "suspended",
    "act now",
    "confirm your identity",
    "winner"
]

email = input("Enter email content: ")

found = [word for word in keywords if word in email.lower()]

score = len(found)

print("\nPhishing Scan Results")
print("---------------------")
print("Suspicious keywords:", found)
print("Risk score:", score)

if score == 0:
    print("Risk Level: LOW")
elif score <= 2:
    print("Risk Level: MEDIUM")
else:
    print("Risk Level: HIGH")