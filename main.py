"""FastAPI service exposing CogniStream dashboard metrics."""
import json
import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data/processed/dashboard_kpis.json"

app = FastAPI(
    title="CogniStream API",
    description="Developer activity and flow analytics API",
    version="1.0.0",
)

origins = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def read_payload():
    if not DATA_FILE.exists():
        raise HTTPException(status_code=503, detail="Dashboard data is not generated. Run: python -m src.pipeline.process_events")
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

@app.get("/")
def root():
    return {"message": "Welcome to CogniStream API", "status": "running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy", "data_available": DATA_FILE.exists()}

@app.get("/api/v1/dashboard")
def dashboard():
    return read_payload()

@app.get("/api/v1/overview")
def overview():
    payload = read_payload()
    return {"overall_kpis": payload["overall_kpis"], "generated_at": payload.get("generated_at")}

@app.get("/api/v1/developers")
def developers():
    payload = read_payload()
    return {"total_developers": len(payload["developer_metrics"]), "developers": payload["developer_metrics"]}

@app.get("/api/v1/developers/{developer_id}")
def developer(developer_id: str):
    payload = read_payload()
    for item in payload["developer_metrics"]:
        if item["developer_id"] == developer_id:
            return item
    raise HTTPException(status_code=404, detail=f"Developer {developer_id} not found")
