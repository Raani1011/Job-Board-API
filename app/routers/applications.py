import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User, UserRole
from app.models.job import Job
from app.models.application import Application, AppStatus
from app.schemas.application import ApplicationOut, ApplicationStatusUpdate

router = APIRouter(prefix="/applications", tags=["Applications"])

UPLOAD_DIR = "uploads/resumes"
ALLOWED_TYPES = {
    "application/pdf",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
}

@router.post("/jobs/{job_id}/apply", response_model=ApplicationOut, status_code=201)
async def apply_to_job(
    job_id: int,
    cover_letter: Optional[str] = Form(None),
    resume: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != UserRole.jobseeker:
        raise HTTPException(status_code=403, detail="Only job seekers can apply")
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    existing = db.query(Application).filter(
        Application.job_id == job_id,
        Application.applicant_id == current_user.id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="You already applied to this job")

    resume_path = None
    if resume:
        if resume.content_type not in ALLOWED_TYPES:
            raise HTTPException(status_code=400, detail="Only PDF and Word documents are allowed")
        ext = os.path.splitext(resume.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        resume_path = os.path.join(UPLOAD_DIR, filename)
        os.makedirs(UPLOAD_DIR, exist_ok=True)
        with open(resume_path, "wb") as f:
            content = await resume.read()
            f.write(content)

    application = Application(
        job_id=job_id,
        applicant_id=current_user.id,
        cover_letter=cover_letter,
        resume_path=resume_path,
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application

@router.get("/my", response_model=List[ApplicationOut])
def my_applications(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Application).filter(Application.applicant_id == current_user.id).all()

@router.get("/jobs/{job_id}/applicants", response_model=List[ApplicationOut])
def view_applicants(job_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    if job.employer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your job listing")
    return db.query(Application).filter(Application.job_id == job_id).all()

@router.patch("/{application_id}/status", response_model=ApplicationOut)
def update_status(
    application_id: int,
    status_data: ApplicationStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    app = db.query(Application).filter(Application.id == application_id).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    job = db.query(Job).filter(Job.id == app.job_id).first()
    if job.employer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your job listing")
    app.status = status_data.status
    db.commit()
    db.refresh(app)
    return app