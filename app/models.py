from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class ApplicationGroup(Base):
    __tablename__ = "application_groups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)
    emmail = Column(String, nullable=False)
    latency_slo = Column(Float, nullable=True)
    success_rate_slo = Column(Float, nullable=True)
    services = relationship("Service", back_populates="application_group")

class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)
    dev_owner_mail = Column(String, nullable=True)
    qa_owner_mail = Column(String, nullable=True)
    manager_mail = Column(String, nullable=True)
    criticality = Column(String, nullable=True)
    technology = Column(String, nullable=True)
    type = Column(String, nullable=True)
    latency_slo = Column(Float, nullable=True)
    success_rate_slo = Column(Float, nullable=True)
    application_group_id = Column(Integer, ForeignKey("application_groups.id"), nullable=False)

    # Optional: relationship for easier querying
    application_group = relationship("ApplicationGroup", back_populates="services")