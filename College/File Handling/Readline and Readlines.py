file_path = r"E:\Python.vscode\College\File Handling\a.txt"

# Writing data
with open(file_path, "w") as f:
    f.write("Python\n")
    f.write("Java\n")
    f.write("C Programming\n")

# Using readline()
with open(file_path, "r") as f:
    print("Using readline():")
    print(f.readline())
    print(f.readline())

# Using readlines()
with open(file_path, "r") as f:
    print("Using readlines():")
    print(f.readlines())