# File Read & Write Challenge 🖋️

def modify_file(input_file, output_file):
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Example modification: convert text to uppercase
        modified_content = content.upper()

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(modified_content)

        print(f"✅ Modified file written successfully to {output_file}")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")


# Example usage
modify_file("input.txt", "output.txt")
