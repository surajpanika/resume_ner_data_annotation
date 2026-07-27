import os
import re

INPUT_FOLDER = "data/raw/text_resumes"
OUTPUT_FOLDER = "data/cleaned"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def clean_text(text):
    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Remove phone numbers
    text = re.sub(r"\+?\d[\d\s\-\(\)]{8,}\d", " ", text)

    # Remove extra spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove multiple blank lines
    text = re.sub(r"\n+", "\n", text)

    # Remove non-ASCII characters
    text = re.sub(r"[^\x00-\x7F]+", " ", text)

    # Remove special characters except common punctuation
    text = re.sub(r"[^a-zA-Z0-9.,;:()\-\/\n ]", " ", text)

    # Remove extra spaces again
    text = re.sub(r"\s+", " ", text).strip()

    return text


for filename in os.listdir(INPUT_FOLDER):
    if filename.lower().endswith(".txt"):

        input_path = os.path.join(INPUT_FOLDER, filename)
        output_path = os.path.join(OUTPUT_FOLDER, filename)

        try:
            with open(input_path, "r", encoding="utf-8") as file:
                text = file.read()

            cleaned_text = clean_text(text)

            with open(output_path, "w", encoding="utf-8") as file:
                file.write(cleaned_text)

            print(f"Processed: {filename}")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

print("All resume text files cleaned successfully.")