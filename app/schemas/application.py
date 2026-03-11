from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.application import AppStatus

class ApplicationOut(BaseModel):
    id: int
    job_id: int
    applicant_id: int
    cover_letter: Optional[str]
    resume_path: Optional[str]
    status: AppStatus
    applied_at: datetime

    model_config = {"from_attributes": True}

class ApplicationStatusUpdate(BaseModel):
    status: AppStatus