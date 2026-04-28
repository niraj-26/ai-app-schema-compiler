from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pipeline import run_pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def root():
    return FileResponse("index.html")

@app.post("/generate")
def generate(request: PromptRequest):
    return run_pipeline(request.prompt)

@app.get("/health")
def health():
    return {"status": "running"}