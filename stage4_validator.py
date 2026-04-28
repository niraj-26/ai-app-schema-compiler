from groq import Groq
from dotenv import load_dotenv
import os
import json
from utils import parse_json_safe

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def validate_and_repair(schemas: dict, intent: dict) -> dict:
    errors = []


    required_keys = ["ui_schema", "api_schema", "db_schema", "auth_schema"]
    for key in required_keys:
        if key not in schemas:
            errors.append(f"Missing section: {key}")

    # Check 2: API roles, auth_schema mein defined hain ya nahi
    if "api_schema" in schemas and "auth_schema" in schemas:
        defined_roles = schemas["auth_schema"].get("roles", [])
        for endpoint in schemas["api_schema"].get("endpoints", []):
            for role in endpoint.get("roles", []):
                if role not in defined_roles:
                    errors.append(
                        f"Role '{role}' used in API but not defined in auth_schema"
                    )

    # Check 3: UI pages exist karti hain ya nahi
    if "ui_schema" in schemas:
        ui_pages = [p["name"] for p in schemas["ui_schema"].get("pages", [])]
        if not ui_pages:
            errors.append("ui_schema has no pages")

    # Koi error nahi — valid return karo
    if not errors:
        return {
            "status": "valid",
            "schemas": schemas,
            "errors": []
        }

    # Errors hain — repair karo
    print(f"Found {len(errors)} errors. Repairing...")
    return repair_schemas(schemas, errors)


def repair_schemas(schemas: dict, errors: list) -> dict:
    system = """You are a schema repair engine.
You will be given broken schemas and a list of errors.
Fix all the errors and return the corrected schemas.
Return ONLY valid JSON, no explanation, no markdown.
Keep the same structure as the input schemas."""

    prompt = f"Schemas: {json.dumps(schemas)}\n\nErrors to fix: {json.dumps(errors)}"

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        max_tokens=3000
    )

    raw = response.choices[0].message.content

    try:
        repaired = parse_json_safe(raw)
        return {
            "status": "repaired",
            "schemas": repaired,
            "errors_found": errors
        }
    except json.JSONDecodeError:
        return {
            "status": "failed",
            "schemas": schemas,
            "errors_found": errors,
            "repair_error": "Repair also returned invalid JSON"
        }