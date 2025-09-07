import argparse
import re
import os

def clean_text(text):
    """
    Cleans up a given text by removing unnecessary tokens,
    repetitive symbols, and excessive whitespace, and returns a single line of text.
    Line breaks are preserved as '\\ln' tokens.
    """
    # Replace actual newlines with a spaced version for better tokenization
    text = text.replace('\n', ' \\ln ')

    # Remove long sequences of repeating characters like '___', '---', '===', and '_ _ _'
    text = re.sub(r'(_|-|=){10,}', ' ', text)
    text = re.sub(r'(_\s){10,}', ' ', text)

    # Replace multiple whitespace characters (including spaces, tabs, and newlines that are now spaces)
    # with a single space.
    text = re.sub(r'\s+', ' ', text)

    # Remove leading/trailing whitespace from the final string.
    text = text.strip()

    return text

def main():
    """
    Main function to run the CLI tool.
    """
    input_file = "input.txt"
    output_file = "output.txt"

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            input_text = f.read()

        cleaned_text = clean_text(input_text)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)

        print(f"Successfully cleaned '{input_file}' and saved to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
