from google import genai
import json

def classify_persona(client, user_message):

    prompt = f"""
Classify the following customer message into exactly one category:

1. Technical Expert
2. Frustrated User
3. Business Executive

Return JSON only.

Message:
{user_message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    cleaned = response.text.replace("```json", "")
    cleaned = cleaned.replace("```", "")
    cleaned = cleaned.strip()

    result = json.loads(cleaned)

    return result["category"]
