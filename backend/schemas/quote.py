from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class QuoteBase(BaseModel):
    company_name: str
    company_size: Optional[str] = None
    budget: float
    security_level: str = "standard"
    solution_type: Optional[str] = None
    notes: Optional[str] = None

class QuoteCreate(QuoteBase):
    user_id: int

class QuoteUpdate(BaseModel):
    company_name: Optional[str] = None
    company_size: Optional[str] = None
    budget: Optional[float] = None
    security_level: Optional[str] = None
    solution_type: Optional[str] = None
    estimated_cost: Optional[float] = None
    security_score: Optional[int] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class QuoteResponse(QuoteBase):
    id: int
    user_id: int
    estimated_cost: Optional[float] = None
    security_score: Optional[int] = None
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
