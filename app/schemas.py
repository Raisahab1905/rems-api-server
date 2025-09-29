from pydantic import BaseModel
from typing import Optional

class ApplicationGroupSchema(BaseModel):
    id: int
    name: str
    description: Optional[str]
    emmail: str
    latency_slo: Optional[float]
    success_rate_slo: Optional[float]

    class Config:
        orm_mode = True
