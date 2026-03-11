# Testing the Job Board API with Postman

Base URL: **http://127.0.0.1:8000** (or your server URL)

---

## 1. Register a user

- **Method:** POST  
- **URL:** `http://127.0.0.1:8000/auth/register`  
- **Headers:** `Content-Type: application/json`  
- **Body (raw JSON):**

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "password": "secret123",
  "role": "jobseeker"
}
```

`role` can be `"jobseeker"` or `"employer"`.  
Create at least one **employer** (to post jobs) and one **jobseeker** (to apply).

---

## 2. Login and get token

Use **one** of these:

### Option A – JSON body (recommended in Postman)

- **Method:** POST  
- **URL:** `http://127.0.0.1:8000/auth/login/json`  
- **Headers:** `Content-Type: application/json`  
- **Body (raw JSON):**

```json
{
  "email": "jane@example.com",
  "password": "secret123"
}
```

Copy the `access_token` from the response.

### Option B – Form body (OAuth2 style)

- **Method:** POST  
- **URL:** `http://127.0.0.1:8000/auth/login`  
- **Body:** select **x-www-form-urlencoded**  
- Add keys: `username` (your email), `password` (your password)

**Important:** Do **not** send JSON to `/auth/login`; it expects form data. Use `/auth/login/json` for JSON.

---

## 3. Use the token on protected routes

For any endpoint that requires login (create job, apply, etc.):

1. Open the request in Postman.  
2. Go to the **Authorization** tab.  
3. **Type:** Bearer Token.  
4. **Token:** paste the `access_token` from the login response.

You can also set a header manually:  
`Authorization: Bearer <your_access_token>`

---

## 4. Endpoints overview

| What              | Method | URL                                           | Auth   |
|-------------------|--------|-----------------------------------------------|--------|
| Root              | GET    | `/`                                           | No     |
| Register          | POST   | `/auth/register`                              | No     |
| Login (JSON)      | POST   | `/auth/login/json`                            | No     |
| Login (form)      | POST   | `/auth/login`                                 | No     |
| Current user      | GET    | `/auth/me`                                    | Bearer |
| List jobs         | GET    | `/jobs/`                                      | No     |
| Get one job       | GET    | `/jobs/{job_id}`                              | No     |
| Create job        | POST   | `/jobs/`                                      | Bearer (employer) |
| Update job        | PUT    | `/jobs/{job_id}`                              | Bearer (owner)   |
| Delete job        | DELETE | `/jobs/{job_id}`                              | Bearer (owner)   |
| Apply to job      | POST   | `/applications/jobs/{job_id}/apply`           | Bearer (jobseeker) |
| My applications   | GET    | `/applications/my`                            | Bearer |
| Applicants list   | GET    | `/applications/jobs/{job_id}/applicants`      | Bearer (employer) |
| Update app status | PATCH  | `/applications/{application_id}/status`       | Bearer (employer) |

---

## 5. Example: Create a job (employer)

- **Method:** POST  
- **URL:** `http://127.0.0.1:8000/jobs/`  
- **Authorization:** Bearer Token (use token from employer login).  
- **Body (raw JSON):**

```json
{
  "title": "Backend Developer",
  "company": "Tech Co",
  "location": "Remote",
  "job_type": "full_time",
  "description": "We are hiring...",
  "salary_min": 80000,
  "salary_max": 120000
}
```

`job_type`: `full_time` | `part_time` | `contract` | `remote`.  
`salary_min` and `salary_max` are optional.

---

## 6. Example: Apply to a job (jobseeker)

- **Method:** POST  
- **URL:** `http://127.0.0.1:8000/applications/jobs/1/apply`  
- **Authorization:** Bearer Token (jobseeker).  
- **Body:** form-data or x-www-form-urlencoded:  
  - `cover_letter`: (optional) text  
  - `resume`: (optional) file (PDF or Word)

For file upload, use **Body → form-data**, key `resume`, type **File**, then choose a file.

---

## 7. Common Postman mistakes

1. **Login returns 422**  
   - Using raw JSON on `/auth/login` → use `/auth/login/json` with JSON, or use `/auth/login` with **x-www-form-urlencoded** and keys `username` (email) and `password`.

2. **401 on protected routes**  
   - Missing or wrong token: set **Authorization → Bearer Token** and paste the full `access_token`.

3. **403 on create job or apply**  
   - Create job: user must have `role: "employer"`.  
   - Apply: user must have `role: "jobseeker"`.

4. **Wrong Content-Type**  
   - Register, login/json, create/update job: use **raw → JSON** and header `Content-Type: application/json`.

5. **Server not running**  
   - Start the API:  
     `uvicorn main:app --reload`  
   - Then use `http://127.0.0.1:8000` in Postman.

---

Interactive docs: **http://127.0.0.1:8000/docs**
