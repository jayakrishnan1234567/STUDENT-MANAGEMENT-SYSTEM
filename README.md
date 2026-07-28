# Student Management System

A CRUD-based Flask web application for student record management, built to
match the "Student Management System" project listed on the resume
(Flask, MySQL).

## Tech stack

- **Backend:** Flask 3 + Flask-SQLAlchemy + Flask-WTF (forms + CSRF protection)
- **Database:** SQLite by default (zero setup) — switchable to MySQL with one setting
- **Frontend:** Server-rendered Jinja2 templates, no separate frontend build step

## Features

- Create, Read, Update, and Delete student records
- Search by name, roll number, or email; filter by year of study
- Live counts: total students, 1st year, 2nd year, 3rd/4th year
- Duplicate roll number / email is caught and shown as a friendly error
- CSRF-protected forms throughout, including the delete action

## Project structure

```
student-management-system/
├── app.py              Flask app + all routes (list, add, edit, delete)
├── config.py             environment-based configuration (SQLite/MySQL switch)
├── extensions.py          shared db and csrf objects
├── models.py               Student model
├── forms.py                 StudentForm (Flask-WTF)
├── requirements.txt
├── .env.example
├── templates/
│   ├── base.html            letterhead layout + flash messages
│   ├── index.html             student register (stats, search, table)
│   └── student_form.html       add/edit form
└── static/css/style.css        styling
```

## Prerequisites

- Python 3.10+
- (Optional) MySQL Server 8+ — only if you want to run on MySQL instead of SQLite

## Setup & run

```bash
cd student-management-system
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env

python app.py
```

Open **http://127.0.0.1:5000** — the database and its tables are created
automatically on first run (SQLite file `student_management.db` appears in
this folder).

## Switching to MySQL (optional)

The resume lists MySQL, so if you want the demo running on it exactly:

1. Create the database:
   ```sql
   CREATE DATABASE student_management_db;
   ```
2. In `.env`, set:
   ```
   DB_ENGINE=mysql
   DB_NAME=student_management_db
   DB_USER=root
   DB_PASSWORD=yourpassword
   DB_HOST=localhost
   DB_PORT=3306
   ```
3. Run the app again:
   ```bash
   python app.py
   ```

No extra system packages needed — the project connects via `PyMySQL` (a
pure-Python MySQL driver), so there's no C compiler or MySQL dev headers to
install.

## Routes

| Method | Route                          | Description                     |
|--------|---------------------------------|-----------------------------------|
| GET    | `/`                              | List/search/filter students       |
| GET/POST | `/students/new`                | Add a new student                 |
| GET/POST | `/students/<id>/edit`          | Edit an existing student          |
| POST   | `/students/<id>/delete`         | Delete a student                  |

## Troubleshooting

- **Port already in use** — another app (like the Django project) may be
  running on a different port; this one defaults to 5000. Change the port
  in the last line of `app.py` if needed.
- **`email-validator` import error** — make sure `pip install -r
  requirements.txt` completed fully; it's a separate package required by
  the email format validator.
- **MySQL connection errors** — confirm the server is running and the
  credentials in `.env` are correct, then restart `python app.py`.
