from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import ApplicationGroup
from app.schemas import ApplicationGroupSchema
from typing import List

router = APIRouter(prefix="/api/v1", tags=["Application Group"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/getApplicationGroup", response_model=List[ApplicationGroupSchema])
def get_application_groups(db: Session = Depends(get_db)):
    return db.query(ApplicationGroup).all()

