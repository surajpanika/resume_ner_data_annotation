import os
import pdfplumber

# Input folder containing PDF resumes
INPUT_FOLDER = "data/raw/pdf_resumes"

# Output folder for text files
OUTPUT_FOLDER = "data/raw/text_resumes"

# Create output folder if it doesn't exist
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Process every PDF in the input folder
for filename in os.listdir(INPUT_FOLDER):

    if filename.lower().endswith(".pdf"):

        pdf_path = os.path.join(INPUT_FOLDER, filename)

        text = ""

        try:
            with pdfplumber.open(pdf_path) as pdf:

                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

            output_filename = os.path.splitext(filename)[0] + ".txt"
            output_path = os.path.join(OUTPUT_FOLDER, output_filename)

            with open(output_path, "w", encoding="utf-8") as file:
                file.write(text)

            print(f"Converted: {filename} -> {output_filename}")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

print("\nAll PDF files have been converted successfully.")