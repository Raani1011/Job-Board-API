# 💼 Job Board API

A production-style **REST API** built with **FastAPI** and **PostgreSQL** featuring JWT authentication, role-based access control, job search & filtering, and resume file uploads.

---

## 🚀 Tech Stack

| Tool | Purpose |
|------|---------|
| FastAPI | Web framework |
| PostgreSQL | Database |
| SQLAlchemy 2.0 | ORM |
| Pydantic v2 | Data validation |
| python-jose | JWT authentication |
| passlib + bcrypt | Password hashing |
| python-multipart | File upload support |

---

## 📁 Project Structure

```
job_board_api/
├── main.py
├── .env
├── .env.example
├── requirements.txt
├── uploads/
│   └── resumes/
└── app/
    ├── core/
    │   ├── config.py
    │   ├── database.py
    │   └── security.py
    ├── models/
    │   ├── user.py
    │   ├── job.py
    │   └── application.py
    ├── schemas/
    │   ├── user.py
    │   ├── job.py
    │   └── application.py
    └── routers/
        ├── auth.py
        ├── jobs.py
        └── applications.py
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/job-board-api.git
cd job-board-api
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
cp .env.example .env
```
Fill in your `.env`:
```
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/job_board_db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Create PostgreSQL database
```sql
CREATE DATABASE job_board_db;
```

### 6. Run the server
```bash
uvicorn main:app --reload
```

Visit **http://127.0.0.1:8000/docs** for the interactive Swagger UI.

---

## 🔑 Authentication

This API uses **JWT Bearer tokens**. To access protected routes:

1. Register at `POST /auth/register`
2. Login at `POST /auth/login` to get your token
3. Add the token to the `Authorization` header:
```
Authorization: Bearer <your_token>
```

---

## 📡 API Endpoints

### Auth
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/auth/register` | No | Register as employer or jobseeker |
| POST | `/auth/login` | No | Login and get JWT token |
| GET | `/auth/me` | Yes | Get current user profile |

### Jobs
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/jobs/` | No | List all jobs (search & filter) |
| GET | `/jobs/{id}` | No | Get a single job |
| POST | `/jobs/` | Employer | Create a job listing |
| PUT | `/jobs/{id}` | Employer | Update your job listing |
| DELETE | `/jobs/{id}` | Employer | Delete your job listing |

### Applications
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/applications/jobs/{id}/apply` | Jobseeker | Apply with resume upload |
| GET | `/applications/my` | Jobseeker | View your applications |
| GET | `/applications/jobs/{id}/applicants` | Employer | View applicants for your job |
| PATCH | `/applications/{id}/status` | Employer | Update application status |

---

## 🔍 Search & Filtering

Filter jobs using query parameters:

```
GET /jobs/?search=engineer
GET /jobs/?job_type=remote
GET /jobs/?salary_min=50000
GET /jobs/?search=engineer&job_type=remote&salary_min=70000&limit=10
```

---

## 👥 User Roles

| Role | Permissions |
|------|------------|
| `employer` | Post jobs, view applicants, update application status |
| `jobseeker` | Browse jobs, apply with resume, track applications |

---

## 📄 License

MIT License — feel free to use this project for learning or building on top of it.