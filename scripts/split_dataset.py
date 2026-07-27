import os
import random
import spacy
from spacy.tokens import DocBin

INPUT_FOLDER = "data/processed"
TRAIN_FOLDER = "data/train"
DEV_FOLDER = "data/dev"

os.makedirs(TRAIN_FOLDER, exist_ok=True)
os.makedirs(DEV_FOLDER, exist_ok=True)

nlp = spacy.blank("en")

all_docs = []

for filename in os.listdir(INPUT_FOLDER):

    if filename.endswith(".spacy"):

        file_path = os.path.join(INPUT_FOLDER, filename)

        db = DocBin().from_disk(file_path)

        docs = list(db.get_docs(nlp.vocab))

        all_docs.extend(docs)

random.shuffle(all_docs)

split_index = int(len(all_docs) * 0.8)

train_docs = all_docs[:split_index]
dev_docs = all_docs[split_index:]

train_db = DocBin()
dev_db = DocBin()

for doc in train_docs:
    train_db.add(doc)

for doc in dev_docs:
    dev_db.add(doc)

train_db.to_disk(os.path.join(TRAIN_FOLDER, "train.spacy"))
dev_db.to_disk(os.path.join(DEV_FOLDER, "dev.spacy"))

print("=" * 50)
print(f"Total Documents : {len(all_docs)}")
print(f"Training Docs   : {len(train_docs)}")
print(f"Validation Docs : {len(dev_docs)}")
print("=" * 50)
print("Dataset split completed successfully.")