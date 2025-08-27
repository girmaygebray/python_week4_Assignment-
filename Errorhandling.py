# Error Handling

def read_file():
    filename = input("Enter the filename: ")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            print("📄 File contents:\n")
            print(f.read())

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"⚠️ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚡ Unexpected error: {e}")

# Run the function
read_file()
