import requests
import json

import json
import re

def extract_info(text):
    prompt = f"""
Extract the following details from the resume.

Return ONLY valid JSON in this format:
{{
  "Name": "",
  "Email": "",
  "Phone": "",
  "Skills": [],
  "Education": [],
  "Experience": []
}}

Rules:
- Do NOT add explanation
- Do NOT add text outside JSON
- If missing, keep empty

Resume:
{text}
"""
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()["response"]

    print("RAW:", result)

    try:
        return json.loads(result)
    except:
        # Try to extract JSON using regex
        match = re.search(r'\{.*\}', result, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                pass

    return {}

