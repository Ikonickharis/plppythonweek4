def modify_content(content):
    # Modify the content here as needed
    return content.upper()  # Example: convert to uppercase

def main():
    filename = input("Enter the name of the file to read: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: Could not read the file '{filename}'.")
        return

    modified_content = modify_content(content)
    new_filename = filename.rsplit('.', 1)[0] + "_modified.txt"

    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
        print(f"Modified file has been saved as '{new_filename}'.")
    except IOError:
        print(f"Error: Could not write to the file '{new_filename}'.")

if __name__ == "__main__":
    main()
