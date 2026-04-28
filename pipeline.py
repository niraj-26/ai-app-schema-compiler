from stage1_intent import extract_intent
from stage2_design import generate_system_design
from stage3_schema import generate_schemas
from stage4_validator import validate_and_repair
import json


def validate_executability(schemas: dict) -> dict:
    endpoints = schemas.get("api_schema", {}).get("endpoints", [])
    tables = schemas.get("db_schema", {}).get("tables", [])

    checks = {
        "has_login_endpoint": any(
            "login" in e["path"]  # Exact match nahi — contains check
            for e in endpoints
        ),
        "has_users_table": any(
            "user" in t["name"].lower()  # "users" ya "user" dono chalega
            for t in tables
        ),
        "has_auth_roles": len(
            schemas.get("auth_schema", {}).get("roles", [])
        ) > 0,
        "has_api_endpoints": len(endpoints) > 0,
        "has_db_tables": len(tables) > 0
    }

    passed = all(checks.values())
    return {"executable": passed, "checks": checks}


def run_pipeline(user_prompt: str) -> dict:
    result = {
        "input": user_prompt,
        "stages": {}
    }

    try:
        print("Running Stage 1: Intent Extraction...")
        intent = extract_intent(user_prompt)
        result["stages"]["intent"] = intent

        print("Running Stage 2: System Design...")
        design = generate_system_design(intent)
        result["stages"]["design"] = design

        print("Running Stage 3: Schema Generation...")
        schemas = generate_schemas(intent, design)
        result["stages"]["raw_schemas"] = schemas

        print("Running Stage 4: Validation + Repair...")
        final = validate_and_repair(schemas, intent)
        result["stages"]["final"] = final

        # Execution check — Stage 4 ke baad
        if final["status"] in ["valid", "repaired"]:
            exec_check = validate_executability(final["schemas"])
            result["stages"]["execution_check"] = exec_check

        result["status"] = "success"

    except json.JSONDecodeError as e:
        result["status"] = "failed"
        result["error"] = f"Invalid JSON returned by model: {str(e)}"

    except Exception as e:
        result["status"] = "failed"
        result["error"] = str(e)

    return result


if __name__ == "__main__":
    test_prompt = "Build a CRM with login, contacts, dashboard, role-based access, and premium plan with payments. Admins can see analytics."
    output = run_pipeline(test_prompt)
    print(json.dumps(output, indent=2))
    with open("output.json", "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n✅ Status: {output['status']}")