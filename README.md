# Student Management API

A student-only REST API built with FastAPI, SQLAlchemy 2, and PostgreSQL. The code is split into API, service, repository, model, schema, and configuration layers.

## Features

- Create, list, retrieve, update, and delete students
- PostgreSQL persistence and automatic table creation at application startup
- Request validation and clear `404` responses for missing students
- Interactive API documentation at `/docs`

## Project layout

```text
app/
  api/routes/       HTTP endpoints
  core/             application settings and database setup
  models/           SQLAlchemy entities
  repositories/     database access
  schemas/          request and response validation
  services/         student business logic
  main.py           FastAPI application
  dependencies.py   shared dependencies
```

## Run locally

1. Create a PostgreSQL database, for example `school_management` (pgAdmin can be used for this).
2. Create and activate a virtual environment, then install dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Set the database connection string. URL-encode special characters in the password.

   ```powershell
   $env:DATABASE_URL = "postgresql+psycopg://postgres:your_password@localhost:5432/school_management"
   ```

4. Start the API:

   ```powershell
   uvicorn app.main:app --reload
   ```

The service is available at `http://127.0.0.1:8000`; Swagger UI is at `http://127.0.0.1:8000/docs`. By default, the API creates the `students` table on startup. Set `AUTO_CREATE_TABLES=false` when using a migration-managed database.

## Student endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/api/v1/students` | Create a student |
| `GET` | `/api/v1/students` | List students (`offset`, `limit`) |
| `GET` | `/api/v1/students/{student_id}` | Get one student |
| `PUT` | `/api/v1/students/{student_id}` | Replace editable student fields |
| `PATCH` | `/api/v1/students/{student_id}` | Update selected student fields |
| `DELETE` | `/api/v1/students/{student_id}` | Delete a student |

Example create request:

```json
{
  "admission_number": "STU-2026-001",
  "first_name": "Asha",
  "last_name": "Kumar",
  "date_of_birth": "2012-04-18",
  "gender": "female",
  "email": "asha@example.com",
  "phone": "+91 90000 00000",
  "address": "12 School Road",
  "grade": "8",
  "section": "A",
  "enrollment_date": "2026-06-01"
}
```

Admission numbers are unique. Email and phone are optional. The API currently has no authentication; add access control before exposing it outside a trusted network.
