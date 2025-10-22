import json
from src.process_transcriptions import process_all_transcriptions

with open("config/settings.json") as cfg:
    settings = json.load(cfg)

input_folder = settings["input_folder"]
output_folder = settings["output_folder"]

print("🚀 Starting transcription processing...")
process_all_transcriptions(input_folder, output_folder)
print("✅ All transcriptions processed successfully!")
