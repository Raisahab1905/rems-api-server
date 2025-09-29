# app/addServices.py

from app.db import SessionLocal
from app.models import Service, ApplicationGroup

def main():
    session = SessionLocal()

    # Fetch application group IDs
    astronomy_group = session.query(ApplicationGroup).filter_by(name="astronomyecom").first()
    orchestrator_group = session.query(ApplicationGroup).filter_by(name="Orchestrator").first()

    if not astronomy_group or not orchestrator_group:
        print("One or both application groups not found. Please check your database.")
        return

    # Services with example data for astronomyecom
    astronomy_services = [
        {
            "name": "accounting",
            "description": "Handles accounting operations",
            "dev_owner_mail": "dev_accounting@astronomy.com",
            "qa_owner_mail": "qa_accounting@astronomy.com",
            "manager_mail": "mgr_accounting@astronomy.com",
            "criticality": "High",
            "technology": "Python/Django",
            "type": "Backend",
            "latency_slo": 100,
            "success_rate_slo": 99.9
        },
        {
            "name": "ad",
            "description": "Advertising service",
            "dev_owner_mail": "dev_ad@astronomy.com",
            "qa_owner_mail": "qa_ad@astronomy.com",
            "manager_mail": "mgr_ad@astronomy.com",
            "criticality": "Medium",
            "technology": "Node.js",
            "type": "Backend",
            "latency_slo": 150,
            "success_rate_slo": 99.5
        },
        {
            "name": "cart",
            "description": "Shopping cart management",
            "dev_owner_mail": "dev_cart@astronomy.com",
            "qa_owner_mail": "qa_cart@astronomy.com",
            "manager_mail": "mgr_cart@astronomy.com",
            "criticality": "High",
            "technology": "Python/Flask",
            "type": "Backend",
            "latency_slo": 120,
            "success_rate_slo": 99.8
        },
        {
            "name": "checkout",
            "description": "Handles checkout process",
            "dev_owner_mail": "dev_checkout@astronomy.com",
            "qa_owner_mail": "qa_checkout@astronomy.com",
            "manager_mail": "mgr_checkout@astronomy.com",
            "criticality": "High",
            "technology": "Java/Spring",
            "type": "Backend",
            "latency_slo": 150,
            "success_rate_slo": 99.9
        },
        {
            "name": "currency",
            "description": "Currency conversion service",
            "dev_owner_mail": "dev_currency@astronomy.com",
            "qa_owner_mail": "qa_currency@astronomy.com",
            "manager_mail": "mgr_currency@astronomy.com",
            "criticality": "Medium",
            "technology": "Python",
            "type": "Backend",
            "latency_slo": 200,
            "success_rate_slo": 99.5
        },
        {
            "name": "email",
            "description": "Email notifications service",
            "dev_owner_mail": "dev_email@astronomy.com",
            "qa_owner_mail": "qa_email@astronomy.com",
            "manager_mail": "mgr_email@astronomy.com",
            "criticality": "Medium",
            "technology": "Node.js",
            "type": "Backend",
            "latency_slo": 100,
            "success_rate_slo": 99.7
        },
        {
            "name": "frontend",
            "description": "Web frontend",
            "dev_owner_mail": "dev_frontend@astronomy.com",
            "qa_owner_mail": "qa_frontend@astronomy.com",
            "manager_mail": "mgr_frontend@astronomy.com",
            "criticality": "High",
            "technology": "React",
            "type": "Frontend",
            "latency_slo": 300,
            "success_rate_slo": 99.9
        },
        {
            "name": "frontend-proxy",
            "description": "Frontend proxy layer",
            "dev_owner_mail": "dev_proxy@astronomy.com",
            "qa_owner_mail": "qa_proxy@astronomy.com",
            "manager_mail": "mgr_proxy@astronomy.com",
            "criticality": "High",
            "technology": "NGINX",
            "type": "Proxy",
            "latency_slo": 50,
            "success_rate_slo": 99.99
        }
    ]

    # Services with example data for orchestrator
    orchestrator_services = [
        {
            "name": "backend-api",
            "description": "Main orchestrator API",
            "dev_owner_mail": "dev_backend@orchestrator.com",
            "qa_owner_mail": "qa_backend@orchestrator.com",
            "manager_mail": "mgr_backend@orchestrator.com",
            "criticality": "High",
            "technology": "Python/FastAPI",
            "type": "Backend",
            "latency_slo": 100,
            "success_rate_slo": 99.9
        },
        {
            "name": "backend-aws-consumer",
            "description": "AWS queue consumer",
            "dev_owner_mail": "dev_aws@orchestrator.com",
            "qa_owner_mail": "qa_aws@orchestrator.com",
            "manager_mail": "mgr_aws@orchestrator.com",
            "criticality": "Medium",
            "technology": "Python",
            "type": "Backend",
            "latency_slo": 200,
            "success_rate_slo": 99.5
        }
    ]

    # Insert services for astronomyecom
    for svc_data in astronomy_services:
        existing = session.query(Service).filter_by(name=svc_data["name"]).first()
        if not existing:
            svc = Service(application_group_id=astronomy_group.id, **svc_data)
            session.add(svc)

    for svc_data in orchestrator_services:
        existing = session.query(Service).filter_by(name=svc_data["name"]).first()
        if not existing:
            svc = Service(application_group_id=orchestrator_group.id, **svc_data)
            session.add(svc)


    # Commit changes
    session.commit()
    session.close()

    print("Services with full data added successfully!")

if __name__ == "__main__":
    main()
