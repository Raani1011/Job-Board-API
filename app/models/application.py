from sqlalchemy import Column, Integer, String, Text, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.core.database import Base
import enum

class AppStatus(str, enum.Enum):
    pending = "pending"
    reviewed = "reviewed"
    rejected = "rejected"
    accepted = "accepted"

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    cover_letter = Column(Text, nullable=True)
    resume_path = Column(String, nullable=True)
    status = Column(Enum(AppStatus), default=AppStatus.pending)
    applied_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    applicant_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    job = relationship("Job", back_populates="applications")
    applicant = relationship("User", backref="applications")