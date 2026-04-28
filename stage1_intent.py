from groq import Groq
from dotenv import load_dotenv
import os
from utils import parse_json_safe

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_intent(user_prompt: str) -> dict:
    system = """You are an intent extraction engine.
Extract structured information from the user's app description.
Return ONLY valid JSON, no explanation, no markdown.

JSON format:
{
  "app_type": "string",
  "core_features": ["list of features"],
  "user_roles": ["list of roles"],
  "business_rules": ["list of rules"],
  "has_payments": boolean,
  "has_analytics": boolean
}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=1000
    )

    raw = response.choices[0].message.content
    return parse_json_safe(raw)