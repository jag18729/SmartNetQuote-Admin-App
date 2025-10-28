from sqlalchemy.orm import Session
from models.quote import Quote
from schemas.quote import QuoteCreate, QuoteUpdate
from typing import List, Optional

class QuoteService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_quote(self, quote_data: QuoteCreate) -> Quote:
        quote = Quote(**quote_data.model_dump())
        
        # Calculate recommendation
        estimated_cost, security_score = self._calculate_recommendation(
            quote_data.budget,
            quote_data.security_level
        )
        quote.estimated_cost = estimated_cost
        quote.security_score = security_score
        
        self.db.add(quote)
        self.db.commit()
        self.db.refresh(quote)
        return quote
    
    def get_quote_by_id(self, quote_id: int) -> Optional[Quote]:
        return self.db.query(Quote).filter(Quote.id == quote_id).first()
    
    def get_all_quotes(self, skip: int = 0, limit: int = 100) -> List[Quote]:
        return self.db.query(Quote).offset(skip).limit(limit).all()
    
    def get_quotes_by_user(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Quote]:
        return self.db.query(Quote).filter(
            Quote.user_id == user_id
        ).offset(skip).limit(limit).all()
    
    def get_quotes_by_status(self, status: str, skip: int = 0, limit: int = 100) -> List[Quote]:
        return self.db.query(Quote).filter(
            Quote.status == status
        ).offset(skip).limit(limit).all()
    
    def update_quote(self, quote_id: int, quote_data: QuoteUpdate) -> Optional[Quote]:
        quote = self.get_quote_by_id(quote_id)
        if not quote:
            return None
        
        update_data = quote_data.model_dump(exclude_unset=True)
        
        # Recalculate if budget or security level changed
        if "budget" in update_data or "security_level" in update_data:
            budget = update_data.get("budget", quote.budget)
            security_level = update_data.get("security_level", quote.security_level)
            estimated_cost, security_score = self._calculate_recommendation(budget, security_level)
            update_data["estimated_cost"] = estimated_cost
            update_data["security_score"] = security_score
        
        for key, value in update_data.items():
            setattr(quote, key, value)
        
        self.db.commit()
        self.db.refresh(quote)
        return quote
    
    def delete_quote(self, quote_id: int) -> bool:
        quote = self.get_quote_by_id(quote_id)
        if not quote:
            return False
        
        self.db.delete(quote)
        self.db.commit()
        return True
    
    def _calculate_recommendation(self, budget: float, security_level: str) -> tuple[float, int]:
        # Simple recommendation logic
        security_multipliers = {
            "basic": 1.0,
            "standard": 1.3,
            "advanced": 1.7,
            "enterprise": 2.2
        }
        
        multiplier = security_multipliers.get(security_level, 1.0)
        estimated_cost = budget * multiplier
        
        # Security score (1-100)
        security_scores = {
            "basic": 50,
            "standard": 70,
            "advanced": 85,
            "enterprise": 95
        }
        security_score = security_scores.get(security_level, 50)
        
        return estimated_cost, security_score
