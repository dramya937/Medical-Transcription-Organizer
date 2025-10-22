import os
import json
from src.extract_with_openai import extract_medical_info

def process_all_transcriptions(input_folder, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):
        if filename.endswith(".txt"):
            filepath = os.path.join(input_folder, filename)
            with open(filepath, "r") as file:
                text = file.read()

            structured_data = extract_medical_info(text)

            output_path = os.path.join(output_folder, filename.replace(".txt", ".json"))
            with open(output_path, "w") as f:
                json.dump(structured_data, f, indent=4)

            print(f"Processed: {filename}")
