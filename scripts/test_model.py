import os
import spacy

MODEL_PATH = "output/model-best"
TEST_FOLDER = "data/test"
OUTPUT_FOLDER = "predictions"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

nlp = spacy.load(MODEL_PATH)

for filename in os.listdir(TEST_FOLDER):

    if not filename.endswith(".txt"):
        continue

    input_path = os.path.join(TEST_FOLDER, filename)

    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

    doc = nlp(text)

    output_file = os.path.splitext(filename)[0] + "_prediction.txt"
    output_path = os.path.join(OUTPUT_FOLDER, output_file)

    with open(output_path, "w", encoding="utf-8") as out:

        out.write("Predicted Entities\n")
        out.write("=" * 40 + "\n")

        print("\n", filename)
        print("=" * 40)

        if len(doc.ents) == 0:
            out.write("No entities found.\n")
            print("No entities found.")

        else:
            for ent in doc.ents:
                line = f"{ent.text} --> {ent.label_}"
                print(line)
                out.write(line + "\n")

print("\nTesting completed successfully.")
print("Prediction files saved in predictions folder.")