def modify_content(text):
    """
    Example modification: Convert text to uppercase.
    You can change this logic to anything (e.g., replace words, add text, etc.)
    """
    return text.upper()


def main():
    # Ask user for filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content
        modified = modify_content(content)

        # Write modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified)

        print(f"✅ File processed successfully! Modified content saved as '{new_filename}'.")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
