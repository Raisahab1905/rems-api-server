from app.db import SessionLocal
from app.models import ApplicationGroup

def main():
    session = SessionLocal()

    application_groups = [
        {
            "name": "astronomyecom",
            "description": "E-commerce services for Astronomy products",
            "emmail": "admin@astronomyecom.com",
            "latency_slo": 200,
            "success_rate_slo": 99.9
        },
        {
            "name": "Orchestrator",
            "description": "Orchestrator services for internal processing",
            "emmail": "admin@orchestrator.com",
            "latency_slo": 150,
            "success_rate_slo": 99.95
        }
    ]

    for group_data in application_groups:
        existing = session.query(ApplicationGroup).filter_by(name=group_data["name"]).first()
        if not existing:
            group = ApplicationGroup(**group_data)
            session.add(group)

    session.commit()
    session.close()

    print("Application groups added successfully!")

if __name__ == "__main__":
    main()
