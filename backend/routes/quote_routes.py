from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from services.quote_service import QuoteService
from schemas.quote import QuoteCreate, QuoteUpdate, QuoteResponse

router = APIRouter(prefix="/quotes", tags=["quotes"])

@router.post("/", response_model=QuoteResponse, status_code=status.HTTP_201_CREATED)
def create_quote(quote_data: QuoteCreate, db: Session = Depends(get_db)):
    service = QuoteService(db)
    return service.create_quote(quote_data)

@router.get("/", response_model=List[QuoteResponse])
def get_all_quotes(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    service = QuoteService(db)
    
    if status:
        return service.get_quotes_by_status(status, skip=skip, limit=limit)
    elif user_id:
        return service.get_quotes_by_user(user_id, skip=skip, limit=limit)
    else:
        return service.get_all_quotes(skip=skip, limit=limit)

@router.get("/{quote_id}", response_model=QuoteResponse)
def get_quote(quote_id: int, db: Session = Depends(get_db)):
    service = QuoteService(db)
    quote = service.get_quote_by_id(quote_id)
    
    if not quote:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quote not found"
        )
    
    return quote

@router.put("/{quote_id}", response_model=QuoteResponse)
def update_quote(quote_id: int, quote_data: QuoteUpdate, db: Session = Depends(get_db)):
    service = QuoteService(db)
    quote = service.update_quote(quote_id, quote_data)
    
    if not quote:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quote not found"
        )
    
    return quote

@router.delete("/{quote_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_quote(quote_id: int, db: Session = Depends(get_db)):
    service = QuoteService(db)
    success = service.delete_quote(quote_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quote not found"
        )
    
    return None
