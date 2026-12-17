patterns = [
    "select",
    "drop",
    "insert",
    "delete",
    "union",
    "--",
    ";",
    "' or",
    "1=1"
]

def scan_input(user_input):
    detected = []
    text = user_input.lower()

    for pattern in patterns:
        if pattern in text:
            detected.append(pattern)

    if detected:
        print("WARNING: Potentially malicious input detected!")
        print("Matched patterns:", detected)
    else:
        print("Input appears safe.")

user_input = input("Enter input: ")
scan_input(user_input)