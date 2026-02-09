filename = input("Please enter a filename : ")

try:
    with open(filename, "r") as file:
        contents = file.read()
        print("File contents:\n")
        print(contents)

except FileNotFoundError:
    print("Oops! That file doesn't exist yet.")
