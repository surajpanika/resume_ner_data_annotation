import os
import re
from datetime import datetime

import fitz  # PyMuPDF
import spacy

MODEL_PATH = "output/model-best"
INPUT_FILE = "data/test/Professional_Engineering_Resume_Sample (1).pdf"      # Can be .txt or .pdf
OUTPUT_FOLDER = "predictions"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

nlp = spacy.load(MODEL_PATH)


# --------------------------------------------------
# Load Resume (.txt or .pdf)
# --------------------------------------------------

if INPUT_FILE.lower().endswith(".pdf"):

    pdf = fitz.open(INPUT_FILE)
    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

else:

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        text = f.read()


# --------------------------------------------------
# Predict Entities
# --------------------------------------------------

doc = nlp(text)


# --------------------------------------------------
# Calculate Total Experience
# --------------------------------------------------

def calculate_experience(text):

    pattern = r'((?:Jan|January|Feb|February|Mar|March|Apr|April|May|Jun|June|Jul|July|Aug|August|Sep|September|Oct|October|Nov|November|Dec|December)\s+\d{4})\s*(?:-|–|to)\s*((?:Present|Current)|(?:Jan|January|Feb|February|Mar|March|Apr|April|May|Jun|June|Jul|July|Aug|August|Sep|September|Oct|October|Nov|November|Dec|December)\s+\d{4})'

    matches = re.findall(pattern, text, flags=re.IGNORECASE)

    total_months = 0

    for start, end in matches:

        start_date = None
        end_date = None

        for fmt in ("%b %Y", "%B %Y"):

            try:
                start_date = datetime.strptime(start, fmt)
                break
            except:
                pass

        if start_date is None:
            continue

        if end.lower() in ["present", "current"]:
            end_date = datetime.today()
        else:

            for fmt in ("%b %Y", "%B %Y"):

                try:
                    end_date = datetime.strptime(end, fmt)
                    break
                except:
                    pass

        if end_date is None:
            continue

        months = (end_date.year - start_date.year) * 12 + (
            end_date.month - start_date.month
        )

        if months > 0:
            total_months += months

    years = total_months // 12
    months = total_months % 12

    return years, months


years, months = calculate_experience(text)


# --------------------------------------------------
# Print Results
# --------------------------------------------------

print("=" * 50)
print("Predicted Entities")
print("=" * 50)

output_file = os.path.join(OUTPUT_FOLDER, "prediction4.txt")

with open(output_file, "w", encoding="utf-8") as out:

    for ent in doc.ents:

        line = f"{ent.text} --> {ent.label_}"

        print(line)
        out.write(line + "\n")

    out.write("\n")
    out.write("=" * 50 + "\n")
    out.write(f"Estimated Total Experience: {years} Years {months} Months\n")


print("=" * 50)
print(f"Estimated Total Experience: {years} Years {months} Months")
print("=" * 50)
print("Prediction completed successfully.")
print(f"Results saved in {output_file}")