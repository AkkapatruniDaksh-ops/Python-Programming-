file_path = r"E:\Python.vscode\College\File Handling\a.txt"

# 1. r+ mode – Read and write
with open(file_path, "w") as f:
    f.write("Hello Python")

with open(file_path, "r+") as f:
    print("r+ mode:")
    print(f.read())
    f.seek(0)
    f.write("Welcome")

# 2. w+ mode – Write and read
with open(file_path, "w+") as f:
    f.write("Learning File Handling")
    f.seek(0)
    print("\nw+ mode:")
    print(f.read())

# 3. a+ mode – Append and read
with open(file_path, "a+") as f:
    f.write("\nPython Programming")
    f.seek(0)
    print("\na+ mode:")
    print(f.read())

# 4. Check whether file exists
import os

print("\nFile exists:", os.path.exists(file_path))

# 5. Get file size
print("File size:", os.path.getsize(file_path), "bytes")

# 6. Rename a file
new_path = r"E:\Python.vscode\College\File Handling\newfile.txt"

if os.path.exists(new_path):
    os.remove(new_path)

os.rename(file_path, new_path)
print("File renamed successfully!")

# 7. Delete a file
os.remove(new_path)
print("File deleted successfully!")