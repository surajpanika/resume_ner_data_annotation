import os
import json
import spacy
from spacy.tokens import DocBin

INPUT_FOLDER = "data/annotated"
OUTPUT_FOLDER = "data/processed"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

nlp = spacy.blank("en")

for filename in os.listdir(INPUT_FOLDER):

    if not filename.endswith(".json"):
        continue

    input_path = os.path.join(INPUT_FOLDER, filename)

    with open(input_path, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    db = DocBin()

    for task in tasks:

        text = task["data"]["text"]

        doc = nlp.make_doc(text)

        ents = []

        if "annotations" in task:

            for ann in task["annotations"]:

                for r in ann["result"]:

                    if r["type"] != "labels":
                        continue

                    value = r["value"]

                    start = value["start"]
                    end = value["end"]
                    label = value["labels"][0]

                    span = doc.char_span(
                        start,
                        end,
                        label=label,
                        alignment_mode="contract"
                    )

                    if span is not None:
                        ents.append(span)

        from spacy.util import filter_spans
        ents=filter_spans(ents)
        doc.ents = ents
        db.add(doc)

    output_file = os.path.splitext(filename)[0] + ".spacy"
    db.to_disk(os.path.join(OUTPUT_FOLDER, output_file))

    print(f"Converted {filename} -> {output_file}")

print("All JSON files converted successfully.")