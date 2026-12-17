file_path = r"E:\Python.vscode\College\File Handling\a.txt"

# Writing multiple lines
lines = ["Python\n", "Java\n", "C Programming\n"]

with open(file_path, "w") as f:
    f.writelines(lines)

# Reading the file
with open(file_path, "r") as f:
    print(f.read())