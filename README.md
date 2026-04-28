# AI App Schema Compiler

A multi-stage AI pipeline that converts natural language app descriptions into complete, validated application schemas — UI, API, Database, and Auth — automatically.

---

## What It Does

Most AI tools generate text. This generates **structured, validated, executable schemas**.

---

## How It Works — 4 Stage Pipeline
User Input (Natural Language)

↓

Stage 1: Intent Extraction
Parse app type, features, roles, business rules

↓

Stage 2: System Design
Generate pages, entities, user flows, architecture

↓

Stage 3: Schema Generation
Generate UI config + API endpoints + DB tables + Auth rules

↓

Stage 4: Validation + Repair Engine
Detect errors → Auto-repair → Return clean output

↓

Final Output (Validated JSON)

---

## Key Features
- **Multi-Stage Pipeline** — 4 independent stages, not one giant prompt
- **Strict Schema Enforcement** — Always returns valid JSON with required fields
- **Validation + Repair Engine** — Detects inconsistencies and auto-repairs them
- **Cross-Layer Consistency** — API roles must match Auth roles, UI pages must map to API
- **Execution Awareness** — Output is verified to be usable, not just syntactically valid
- **Failure Handling** — Handles vague, conflicting, and incomplete inputs gracefully


---

## Evaluation Results
| Metric | Result |
|--------|--------|
| Success Rate | 100% |
| Real Prompts | 10/10 |
| Edge Cases | 10/10 |
| Avg Response Time | 13.55s |

---

## Tech Stack
| Layer | Tech |
|-------|------|
| Backend | Python, FastAPI |
| AI Model | Llama 3.3 70B (Groq) |
| Frontend | HTML, CSS, JS |

---

## Project Structure

```
ai-app-schema-compiler/
│── main.py              # FastAPI server
│── pipeline.py          # Pipeline orchestrator
│── stage1_intent.py     # Intent extraction
│── stage2_design.py     # System design generation
│── stage3_schema.py     # Schema generation
│── stage4_validator.py  # Validation + repair engine
│── utils.py             # JSON parsing utilities
│── evaluate.py          # Evaluation framework
│── evaluation.json      # Test dataset
│── evaluation_results.json # Evaluation metrics
│── index.html           # Frontend
│── requirements.txt     # Dependencies
```

---

## Run Locally
```bash
git clone https://github.com/YOUR_USERNAME/ai-app-schema-compiler.git
cd ai-app-schema-compiler
pip install -r requirements.txt
```
Add `.env` file:
GROQ_API_KEY=your_key_here

```bash
uvicorn main:app --reload
```

---

## Author
**Neeraj Kumar Gupta** — B.Tech Final Year | 
[LinkedIn](https://www.linkedin.com/in/neeraj-kumar-gupta-1561852b7/) | [GitHub](https://github.com/niraj-26)