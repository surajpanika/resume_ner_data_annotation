# Resume NER Data Annotation and Information Extraction

## Project Overview

This project is a **Resume Named Entity Recognition (NER) Data Annotation and Information Extraction system** developed using Python and spaCy.

The main purpose of the project is to identify and extract important information from resumes automatically. Resume data is annotated with suitable entity labels, converted into spaCy training format, and then used to train a custom NER model.

The trained model can be tested and used to predict entities from new resume text.

## Objectives

- Collect and process resume data.
- Extract text from resume documents.
- Annotate important resume entities.
- Convert annotated JSON data into spaCy format.
- Train a custom spaCy NER model.
- Test the trained model.
- Predict entities from new resumes.
- Evaluate the model performance.
- Demonstrate automated resume information extraction using NLP.

## Technologies Used

- Python
- spaCy
- Natural Language Processing (NLP)
- Named Entity Recognition (NER)
- JSON
- VS Code
- Git
- GitHub

## Libraries Used

### spaCy
Used for NLP processing, NER model training, model loading, and entity prediction.

### DocBin
Used to store and convert annotated training examples into spaCy's binary training format.

### pdfplumber
Used to extract text from PDF resume documents.

### PyMuPDF (fitz)
Used for reading and extracting text from PDF files.

### os
Used for file and folder handling.

### datetime
Used for date and time operations where required.

### random
Used for randomization during data processing or training preparation where required.

## Project Workflow

```text
Resume Collection
       ↓
Resume Text Extraction
       ↓
Data Annotation
       ↓
Annotated JSON Data
       ↓
JSON → spaCy Format
       ↓
Train/Test Data Preparation
       ↓
NER Model Training
       ↓
Model Testing
       ↓
Model Evaluation
       ↓
Resume Entity Prediction
```

## Data Annotation

The resume text is manually annotated to identify important information.

Typical entity categories can include:

- NAME
- EMAIL
- PHONE
- SKILL
- EDUCATION
- ORGANIZATION
- LOCATION
- JOB TITLE
- EXPERIENCE

The exact labels depend on the annotation dataset used in the project.

Example:

```text
Suraj Panika
Python Developer
BCA
Assam
```

Possible annotations:

```text
Suraj Panika     → NAME
Python           → SKILL
BCA              → EDUCATION
Assam            → LOCATION
```

## JSON to spaCy Conversion

The annotated JSON data is converted into spaCy-compatible training data.

```text
Annotated JSON
      ↓
Conversion Script
      ↓
spaCy DocBin
      ↓
.spacy Training Data
```

This makes the annotated data suitable for custom NER model training.

## Model Training

The custom NER model is trained using the annotated resume dataset and spaCy configuration.

The trained model is stored in the project's output directory, for example:

```text
output/model-best/
```

## Model Testing

After training, the model is tested using resume data that was not used for training.

Testing checks whether the model can recognize the expected entities from unseen resume text.

## Resume Prediction

The trained model can be loaded to predict entities from a new resume.

Example input:

```text
Suraj Panika
Skills: Python, C++, HTML, CSS
Education: BCA
Location: Assam
```

Possible output:

```text
Suraj Panika → NAME
Python → SKILL
C++ → SKILL
HTML → SKILL
CSS → SKILL
BCA → EDUCATION
Assam → LOCATION
```

The actual prediction depends on the trained model and dataset.

## Model Evaluation

The model can be evaluated using common NER metrics such as:

- Precision
- Recall
- F1-score

Actual evaluation values should be taken from the project's evaluation output.

```text
Precision : [Actual result]
Recall    : [Actual result]
F1 Score  : [Actual result]
```

## Project Structure

The project contains data, scripts, configuration, model output, and documentation.

A typical structure is:

```text
resume_ner_data_annotation/
│
├── data/
│   ├── raw/
│   ├── annotated/
│   ├── train/
│   ├── test/
│   └── validation/
│
├── scripts/
│   ├── json_to_spacy.py
│   ├── train_model.py
│   ├── test_model.py
│   ├── predict_resume.py
│   └── evaluate_model.py
│
├── output/
│   └── model-best/
│
├── config.cfg
├── README.md
└── requirements.txt
```

> The exact filenames and folders should match the final version of the project.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/surajpanika/resume_ner_data_annotation.git
```

### 2. Enter the Project Folder

```bash
cd resume_ner_data_annotation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

If `requirements.txt` is available:

```bash
pip install -r requirements.txt
```

Main packages used by the project include:

```bash
pip install spacy pdfplumber pymupdf
```

## Running the Project

### Step 1: Convert Annotation Data

Run the JSON-to-spaCy conversion script according to the project's actual script name and paths.

Example:

```bash
python scripts/json_to_spacy.py
```

### Step 2: Train the NER Model

Using the spaCy configuration:

```bash
python -m spacy train config.cfg --output output
```

After successful training, the best model is generally available at:

```text
output/model-best/
```

### Step 3: Test the Model

```bash
python scripts/test_model.py
```

### Step 4: Predict Entities

```bash
python scripts/predict_resume.py
```

### Step 5: Evaluate the Model

```bash
python scripts/evaluate_model.py
```

Use the exact commands and paths from the final scripts if they differ.

## Expected Outcome

The project produces a custom NER model capable of identifying useful information from resumes.

Potential extracted information includes:

- Candidate name
- Email address
- Phone number
- Skills
- Education
- Degree
- Organization
- Job title
- Work experience
- Location

The quality of predictions depends on the amount and quality of annotated data and the model training process.

## Advantages

- Automates resume information extraction.
- Reduces manual resume processing.
- Demonstrates practical NLP and NER.
- Supports custom entity categories.
- Can be applied to new resume documents after training.
- Provides a foundation for automated resume parsing.

## Limitations

- Model performance depends on annotation quality.
- A small training dataset may reduce generalization.
- Different resume formats can affect text extraction.
- Unseen wording or unusual layouts may produce incorrect predictions.
- More training data may be required for better performance.

## Future Scope

Possible improvements include:

- Increasing the annotated resume dataset.
- Adding more entity categories.
- Improving annotation consistency.
- Improving model evaluation.
- Using transformer-based NLP models.
- Building a web-based resume parser.
- Adding resume and job-description skill matching.
- Creating an API for the trained model.
- Developing an automated candidate screening system.

## Data Privacy

Resume documents may contain personal information such as names, phone numbers, email addresses, and addresses.

For real-world use:

- Use resume data only with appropriate permission.
- Avoid publishing sensitive personal information.
- Anonymize personal data when possible.
- Store resume data securely.

## Author

**Suraj Panika**

Resume NER Data Annotation and Information Extraction Project

## License

This project is developed for educational and academic purposes.

## Conclusion

This project demonstrates a complete NLP workflow for resume information extraction:

```text
Data Collection
      ↓
Text Extraction
      ↓
Data Annotation
      ↓
Data Conversion
      ↓
NER Model Training
      ↓
Model Testing
      ↓
Model Evaluation
      ↓
Resume Entity Prediction
```

The project provides a practical foundation for building automated resume parsing and information extraction systems using Python and spaCy.
