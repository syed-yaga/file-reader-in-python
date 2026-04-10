file_path = input("Enter the file path: ")

with open(file_path, "r") as file:
    content = file.read()
    print("\nFile content:\n")
    print(content)