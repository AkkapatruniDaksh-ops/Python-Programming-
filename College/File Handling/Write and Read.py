# Writing data into a file
with open(r"E:\Python.vscode\College\File Handling\a.txt", "w") as f:
    f.write("Hello Python!")

# Reading data from a file
with open(r"E:\Python.vscode\College\File Handling\a.txt", "r") as f:
    print(f.read())