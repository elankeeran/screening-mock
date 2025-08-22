from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timezone
import os

app = FastAPI(title="Screening Mock", version="1.0.0")

class CustomerProfile(BaseModel):
    persona: Optional[str] = None
    nationality: Optional[str] = None
    residency: Optional[str] = None
    pep_flag: Optional[bool] = None
    segment: Optional[str] = None
    age: Optional[int] = None

class ScreeningRequest(BaseModel):
    case_id: str = Field(..., description="Unique case ID")
    customer_profile: Optional[CustomerProfile] = None

@app.get("/")
def root():
    return {"ok": True, "service": "screening-mock"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/screening/summary")
def screening_summary(payload: ScreeningRequest, authorization: Optional[str] = Header(None)):
    expected = os.getenv("AUTH_TOKEN", "")
    if expected and authorization != f"Bearer {expected}":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {
        "sanctions": {"status": "clear", "severity": "low", "provider": "mock", "queried_at": datetime.now(timezone.utc).isoformat()},
        "pep": {"status": "clear", "severity": "low", "provider": "mock", "queried_at": datetime.now(timezone.utc).isoformat()},
        "adverse_media": {"hits": 0, "severity": "none", "provider": "mock", "queried_at": datetime.now(timezone.utc).isoformat()}
    }
