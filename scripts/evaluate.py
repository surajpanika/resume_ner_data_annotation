import os
import subprocess

MODEL_PATH = "output/model-best"
DEV_DATA = "data/dev/dev.spacy"
REPORT_FOLDER = "reports"
REPORT_FILE = os.path.join(REPORT_FOLDER, "evaluation.json")

os.makedirs(REPORT_FOLDER, exist_ok=True)

command = [
    "python",
    "-m",
    "spacy",
    "evaluate",
    MODEL_PATH,
    DEV_DATA,
    "--output",
    REPORT_FILE
]

try:
    subprocess.run(command, check=True)
    print("=" * 50)
    print("Model evaluation completed successfully.")
    print(f"Evaluation report saved to: {REPORT_FILE}")
    print("=" * 50)

except subprocess.CalledProcessError:
    print("Evaluation failed. Check model path and dev.spacy.")