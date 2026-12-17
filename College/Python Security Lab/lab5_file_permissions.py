import os
import stat

filename = input("Enter filename: ")

if os.path.exists(filename):
    file_stat = os.stat(filename)

    print("\nFile Permission Details")
    print("-----------------------")
    print("File Name:", filename)
    print("Permission:", stat.filemode(file_stat.st_mode))
    print("Octal Permission:", oct(file_stat.st_mode & 0o777))

    if os.access(filename, os.W_OK):
        print("File is writable")
    else:
        print("File is not writable")

    if file_stat.st_mode & stat.S_IWOTH:
        print("WARNING: File is world-writable!")
    else:
        print("File is not world-writable")

else:
    print("File does not exist")