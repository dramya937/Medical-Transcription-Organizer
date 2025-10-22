import openai
import json

def extract_medical_info(transcription_text: str) -> dict:
    """Send transcription text to OpenAI and return structured JSON."""

    prompt = f"""
    You are a medical data assistant.
    Extract key patient information from the following transcription 
    and return the output in JSON format with these fields:
    patient_name, age, gender, symptoms, diagnosis, medications, dosage, follow_up.

    Transcription:
    {transcription_text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    reply = response.choices[0].message["content"]

    try:
        structured_data = json.loads(reply)
    except json.JSONDecodeError:
        structured_data = {"error": "Invalid JSON returned", "raw_output": reply}

    return structured_data
