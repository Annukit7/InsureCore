from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from decimal import Decimal
from typing import List

app = FastAPI(title="InsureCore Analytics Engine", version="1.0.0")

class Claim(BaseModel):
    amount: Decimal = Field(gt=0)
    processing_days: int = Field(ge=0, le=3650)
    status: str

class Batch(BaseModel):
    claims: List[Claim]

@app.get("/health")
def health():
    return {"status": "ok", "service": "insurecore-analytics"}

@app.post("/analytics/claims")
def claims_analytics(batch: Batch):
    if not batch.claims:
        raise HTTPException(status_code=400, detail="At least one claim is required")
    total = len(batch.claims)
    amounts = [c.amount for c in batch.claims]
    return {
        "claim_count": total,
        "total_amount": str(sum(amounts, Decimal("0"))),
        "average_processing_days": round(sum(c.processing_days for c in batch.claims) / total, 2),
        "status_breakdown": {s: sum(1 for c in batch.claims if c.status == s) for s in sorted({c.status for c in batch.claims})},
        "high_value_indicators": sum(1 for c in batch.claims if c.amount >= Decimal("100000")),
        "note": "Indicators support human review and do not make underwriting decisions."
    }
