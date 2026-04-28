from groq import Groq
from dotenv import load_dotenv
import os
import json
from utils import parse_json_safe

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_schemas(intent: dict, design: dict) -> dict:
    system = """You are a schema generator.
Generate complete schemas for UI, API, Database, and Auth.
Return ONLY valid JSON, no explanation, no markdown.

Format:
{
  "ui_schema": {
    "pages": [
      {
        "name": "string",
        "route": "string",
        "components": ["list of UI components on this page"]
      }
    ]
  },
  "api_schema": {
    "endpoints": [
      {
        "path": "string",
        "method": "GET or POST or PUT or DELETE",
        "auth_required": true or false,
        "roles": ["list of roles that can access this"]
      }
    ]
  },
  "db_schema": {
    "tables": [
      {
        "name": "string",
        "columns": [
          {"name": "string", "type": "string"}
        ]
      }
    ]
  },
  "auth_schema": {
    "roles": ["list of all roles"],
    "permissions": {
      "role_name": ["list of endpoint paths this role can access"]
    }
  }
}"""

    prompt = f"Intent: {json.dumps(intent)}\nDesign: {json.dumps(design)}"

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        max_tokens=3000
    )

    raw = response.choices[0].message.content
    return parse_json_safe(raw)