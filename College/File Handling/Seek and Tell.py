file_path = r"E:\Python.vscode\College\File Handling\a.txt"

# Writing data
with open(file_path, "w") as f:
    f.write("Python Programming")

# Using tell()
with open(file_path, "r") as f:
    print("Initial position:", f.tell())

    print("First 6 characters:", f.read(6))

    print("Current position:", f.tell())

    # Using seek()
    f.seek(0)

    print("Position after seek():", f.tell())

    print("Reading again:", f.read())