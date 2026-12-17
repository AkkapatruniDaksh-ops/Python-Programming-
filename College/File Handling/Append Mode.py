# Writing data into a file
with open(r"E:\Python.vscode\College\File Handling\a.txt", "w") as f:
    f.write("Hello Python!\n")

# Appending data to the file
with open(r"E:\Python.vscode\College\File Handling\a.txt", "a") as f:
    f.write("Welcome to File Handling!\n")
    f.write("Learning Python is easy.")

# Reading the file
with open(r"E:\Python.vscode\College\File Handling\a.txt", "r") as f:
    print(f.read())