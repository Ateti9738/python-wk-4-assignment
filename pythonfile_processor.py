import os

def process_file_with_error_handling():
    """
    Prompts the user for a filename, reads its content,
    modifies it, and writes the result to a new file.
    Includes robust error handling for common file-related issues.
    """
    input_filename = ""
    # Use a loop to repeatedly ask the user for a filename until a valid one is provided.
    while True:
        try:
            # Prompt the user for the name of the file to be read
            input_filename = input("Enter the name of the file to read (e.g., my_text.txt): ")
            
            # Check if the input is not empty
            if not input_filename:
                print("Filename cannot be empty. Please try again.")
                continue

            # Open the file for reading ('r' mode)
            with open(input_filename, 'r') as file_to_read:
                # Read the entire content of the file into a single string
                original_content = file_to_read.read()

            # Create the output filename
            # This ensures we don't overwrite the original file
            base, ext = os.path.splitext(input_filename)
            output_filename = f"{base}_modified{ext}"

            # Modify the content (for this example, we'll convert it to uppercase)
            modified_content = original_content.upper()

            # Open a new file for writing ('w' mode). If it exists, it will be overwritten.
            with open(output_filename, 'w') as file_to_write:
                # Write the modified content to the new file
                file_to_write.write(modified_content)

            # Print a success message
            print("\nFile processing successful! 🚀")
            print(f"Original content from '{input_filename}' has been converted to uppercase and saved to '{output_filename}'.")
            
            # Break the loop on success
            break

        except FileNotFoundError:
            # Catch the specific error if the file doesn't exist
            print(f"Error: The file '{input_filename}' was not found. Please check the filename and try again.")
            
        except Exception as e:
            # Catch any other potential errors during file handling
            print(f"An unexpected error occurred: {e}")
            # Continue the loop to allow the user to try again
            
# Call the function to run the program
if __name__ == "__main__":
    process_file_with_error_handling()
