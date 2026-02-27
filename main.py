from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Dict
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RunRequest(BaseModel):
    band_name: str | None = None
    email: str | None = None
    ig_url: str | None = None
    competitors: list[str] | None = None
    goal: str | None = None
    time_per_week: int | None = None
    budget: str | None = None
    raw: Dict[str, Any] | None = None  # fallback to store anything Zapier sends

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/run")
def run(req: RunRequest):
    band = req.band_name or "Test Band"
    return {
        "BAND_NAME": band,
        "SUMMARY": "Quick diagnosis based on your inputs (mock).",
        "POSITIONING": "You sit between competitor A and B (mock).",
        "BENCHMARK": "Your engagement: 2.1% | Niche avg: 3.4% (mock).",
        "PILLARS": "1) Performance\n2) Personality\n3) Education\n4) Community",
        "WEEK1": "3 reels + 1 carousel + daily stories",
        "WEEK2": "Hook testing week (2 variants per format)",
        "WEEK3": "Collab/duet + community engagement push",
        "WEEK4": "Conversion push: presave/Spotify CTA + pinned posts",
        "KPIS": "Target: +15% followers, 3.5% engagement, +20% profile visits"
    }
