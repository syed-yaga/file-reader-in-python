file_path = input("Enter the file path: ")

try:
    with open(file_path, "r") as file:
        content = file.read()
        print("\nFile content:\n")
        print(content)
except FileNotFoundError:
    print("Error: File not found. Please check the path and try again.")