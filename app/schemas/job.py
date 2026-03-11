from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.job import JobType

class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    job_type: JobType = JobType.full_time
    description: str
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None

class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[JobType] = None
    description: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None

class JobOut(BaseModel):
    id: int
    title: str
    company: str
    location: str
    job_type: JobType
    description: str
    salary_min: Optional[int]
    salary_max: Optional[int]
    employer_id: int
    created_at: datetime

    model_config = {"from_attributes": True}