# LearnHub API

LearnHub is a backend API for managing online courses. Teachers create courses and assignments, students join with a code and submit their work as files, and teachers grade it.

## What it can do

- Register and log in with email and password (JWT tokens)
- Create courses; students join a course with a join code
- Create assignments with a due date and maximum marks
- Submit a PDF or DOCX file (up to 5 MB) for an assignment
- Replace or withdraw a submission until it is graded
- Grade a submission with marks and feedback
- Download submitted files (only the student and the course's teacher)
- API documentation page (Swagger)

## Roles

There is no fixed teacher or student account. A person is the teacher of the courses they create and a student in the courses they join. Anyone who is not part of a course cannot see it.

## Built with

Python, Django, Django REST Framework, PostgreSQL, JWT (SimpleJWT), drf-spectacular

## API endpoints

| Area | Endpoints |
|---|---|
| Auth | `POST /api/auth/register/`, `POST /api/auth/login/`, `POST /api/auth/token/refresh/`, `GET, PUT, PATCH /api/auth/me/` |
| Courses | `GET, POST /api/courses/`, `GET, PUT, PATCH, DELETE /api/courses/{id}/`, `GET /api/courses/{id}/students/` |
| Enrollment | `POST /api/enrollments/` (join with code), `GET /api/enrollments/`, `DELETE /api/enrollments/{id}/` |
| Assignments | `GET, POST /api/assignments/`, `GET, PUT, PATCH, DELETE /api/assignments/{id}/` |
| Submissions | `GET, POST /api/submissions/`, `GET, PATCH, DELETE /api/submissions/{id}/`, `PATCH /api/submissions/{id}/grade/`, `GET /api/submissions/{id}/download/` |

## How to run

You need Python (the version from `python --version`) and PostgreSQL.

```bash
git clone https://github.com/Zohaib-Bashir99/learnhub.git
cd learnhub
python -m venv venv
venv\Scripts\activate        # on macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create an empty PostgreSQL database, copy `.env.example` to `.env`, and fill in the values below. Then:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/api/schema/swagger-ui/`, register a user, log in, click **Authorize** and paste the access token.

## Environment variables

| Name | What it is |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | `True` while developing |
| `ALLOWED_HOSTS` | allowed host names, separated by commas |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | PostgreSQL connection |