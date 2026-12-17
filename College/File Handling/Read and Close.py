file_path = r"E:\Python.vscode\College\File Handling\a.txt"

# Writing data
f = open(file_path, "w")
f.write("Welcome to Python Programming")
f.close()

# Reading specific number of characters
f = open(file_path, "r")
print("First 7 characters:", f.read(7))

# Reading remaining content
print("Remaining content:", f.read())

# Closing the file
f.close()

print("File closed successfully:", f.closed)