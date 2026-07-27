import subprocess
import os

CONFIG_FILE = "config.cfg"
TRAIN_DATA = "data/train/train.spacy"
DEV_DATA = "data/dev/dev.spacy"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

command = [
    "python",
    "-m",
    "spacy",
    "train",
    CONFIG_FILE,
    "--output",
    OUTPUT_DIR,
    "--paths.train",
    TRAIN_DATA,
    "--paths.dev",
    DEV_DATA
]

try:
    subprocess.run(command, check=True)
    print("=" * 50)
    print("Model training completed successfully.")
    print("Best model saved in : output/model-best")
    print("Last model saved in : output/model-last")
    print("=" * 50)

except subprocess.CalledProcessError:
    print("Training failed. Check your config.cfg and training data.")