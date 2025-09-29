from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import Service, ApplicationGroup
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api/v1")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{application_group}/{service_name}")
def get_service_detail(application_group: str, service_name: str):
    db = next(get_db())
    group = db.query(ApplicationGroup).filter_by(name=application_group).first()
    if not group:
        raise HTTPException(status_code=404, detail="Application group not found")
    
    service = db.query(Service).filter_by(application_group_id=group.id, name=service_name).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    return {
        "id": service.id,
        "name": service.name,
        "description": service.description,
        "dev_owner_mail": service.dev_owner_mail,
        "qa_owner_mail": service.qa_owner_mail,
        "manager_mail": service.manager_mail,
        "criticality": service.criticality,
        "technology": service.technology,
        "type": service.type,
        "latency_slo": service.latency_slo,
        "success_rate_slo": service.success_rate_slo,
        "application_group_id": service.application_group_id
    }

# Get all services for an application group
@router.get("/{application_group}")
def get_services(application_group: str):
    db = next(get_db())
    group = db.query(ApplicationGroup).filter_by(name=application_group).first()
    if not group:
        raise HTTPException(status_code=404, detail="Application group not found")
    
    services = db.query(Service).filter_by(application_group_id=group.id).all()
    return {
        "application_group": group.name,
        "services": [
            {
                "id": s.id,
                "name": s.name,
                "description": s.description,
                "dev_owner_mail": s.dev_owner_mail,
                "qa_owner_mail": s.qa_owner_mail,
                "manager_mail": s.manager_mail,
                "criticality": s.criticality,
                "technology": s.technology,
                "type": s.type,
                "latency_slo": s.latency_slo,
                "success_rate_slo": s.success_rate_slo,
                "application_group_id": s.application_group_id
            }
            for s in services
        ]
    }
