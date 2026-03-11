from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.routers import auth, jobs, applications
from app.models import user, job, application  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Job Board API",
    description="A REST API for posting jobs, applying with resumes, and managing applications.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(jobs.router)
app.include_router(applications.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to the Job Board API 🚀", "docs": "/docs"}