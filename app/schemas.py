from datetime import datetime
from typing import Dict, List, Any, Optional
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    email: str
    user_id: Optional[str] = None  # If not provided, will auto-generate

class UserOut(BaseModel):
    id: int
    user_id: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True

class EntryCreate(BaseModel):
    user_id: str  # Changed to string to accept user_id field
    text: str = Field(min_length=1)

class EntryOut(BaseModel):
    id: int
    user_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes = True

class AnalysisOut(BaseModel):
    entry_id: int
    scores: Dict[str, float]

class RiskOut(BaseModel):
    user_id: int
    risk_score: float
    risk_level: str
    date: datetime

    class Config:
        from_attributes = True

class AnalyzeResponse(BaseModel):
    entry: EntryOut
    analysis: AnalysisOut
    risk: RiskOut
    advanced_analysis: Optional[Dict[str, Any]] = None
