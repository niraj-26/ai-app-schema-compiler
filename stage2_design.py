from groq import Groq
from dotenv import load_dotenv
import os
import json
from utils import parse_json_safe

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_system_design(intent: dict) -> dict:
    system = """You are a system architect.
Given structured app intent, generate the app architecture.
Return ONLY valid JSON, no explanation, no markdown.

Format:
{
  "pages": [
    {"name": "string", "route": "string", "access": ["roles"]}
  ],
  "entities": [
    {"name": "string", "description": "string"}
  ],
  "flows": ["list of user flows"]
}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"App Intent: {json.dumps(intent)}"}
        ],
        max_tokens=1500
    )

    raw = response.choices[0].message.content
    return parse_json_safe(raw)