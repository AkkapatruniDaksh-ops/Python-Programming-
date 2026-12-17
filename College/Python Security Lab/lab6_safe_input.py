correct_pin = "4321"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    try:
        pin = input("Enter your PIN: ")

        if len(pin) > 8:
            raise ValueError("PIN must not exceed 8 characters")

        if not pin.isdigit():
            raise ValueError("PIN must contain only numbers")

        if pin == correct_pin:
            print("Access Granted!")
            break
        else:
            print("Incorrect PIN!")
            attempts += 1

    except ValueError as e:
        print("Invalid Input:", e)
        attempts += 1

    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        break

else:
    print("Access Denied! Maximum attempts reached.")