Organizing Medical Transcriptions with the OpenAI API
======================================================

Overview:
This project automates the extraction of structured data from unstructured medical transcriptions using the OpenAI API.
It helps reduce manual effort and improve accuracy in healthcare documentation.

How it Works:
1. Input: Place transcription files (.txt) in data/transcripts/
2. Run: Execute main.py to start processing.
3. Output: Extracted structured JSON files will appear in data/output/

Folder Structure:
- data/transcripts/ : Input medical transcriptions
- data/output/      : Structured AI outputs
- src/              : Core processing scripts
- config/           : Configuration files
- requirements.txt  : Dependencies list
- main.py           : Entry point

Example Input:
Patient John Doe, 54-year-old male, reports shortness of breath and fatigue.
ECG indicates atrial fibrillation. Prescribed warfarin 5mg daily. Follow-up in two weeks.

Example Output (JSON):
{
  "patient_name": "John Doe",
  "age": 54,
  "gender": "male",
  "symptoms": ["shortness of breath", "fatigue"],
  "diagnosis": "Atrial fibrillation",
  "medications": ["warfarin"],
  "dosage": "5mg daily",
  "follow_up": "two weeks"
}

Usage:
pip install -r requirements.txt
python main.py

Note:
- Replace your OpenAI API key in your environment before running.
- Output files are automatically saved in JSON format.
