# file_challenge.py

def main():
    # Ask user for input file
    input_file = input("Enter the filename to read: ")

    try:
        # Read the original file
        with open(input_file, "r") as file:
            content = file.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Write to a new file
        output_file = "modified_" + input_file
        with open(output_file, "w") as new_file:
            new_file.write(modified_content)

        print(f"Modified content written to '{output_file}' successfully!")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied for '{input_file}'.")
    except IOError as e:
        print(f"An unexpected I/O error occurred: {e}")

if __name__ == "__main__":
    main()
