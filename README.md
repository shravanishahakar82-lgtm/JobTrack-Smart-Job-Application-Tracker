# JobTrack – Smart Job Application Management System

JobTrack is a Django-based web application designed to help users organize, track, and manage their job applications in one place.

It provides a centralized dashboard where users can monitor application progress, update job statuses, search and filter applications, and visualize their job search activity through interactive charts.

## Features

- User Registration, Login and Logout
- Add, View, Edit and Delete Job Applications
- Track application status:
  - Wishlist
  - Applied
  - Pending
  - Online Assessment
  - Interview
  - Selected
  - Rejected
  - Withdrawn
- Store company name, job role, location, salary and job type
- Record application dates and interview dates
- Add job links and personal notes
- Search by company name, job role and location
- Filter applications by status and job type
- Pagination for application records
- Dashboard with application statistics
- Interactive charts using Chart.js
- Form validation
- SQLite database integration

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Django | Backend Framework |
| HTML | Page Structure |
| CSS | Styling and UI |
| JavaScript | Interactive Elements |
| SQLite | Database |
| Chart.js | Data Visualization |
| VS Code | Development Environment |

## Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard-overview.webp)

### Dashboard Analytics
![Dashboard Analytics](screenshots/dashboard-analytics.webp)

### Monthly Application Trend and Search Filters
![Monthly Trend and Filters](screenshots/monthly-trend-and-filters.webp)

### Recent Applications and Pagination
![Applications and Pagination](screenshots/recent-applications-and-pagination.webp)

## Getting Started

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd JobTrack
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install Django

```bash
pip install django
```

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Project Structure

```text
JobTrack/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── jobs/
│   ├── migrations/
│   ├── static/
│   │   └── jobs/
│   │       └── style.css
│   ├── templates/
│   │   ├── jobs/
│   │   │   ├── add_job.html
│   │   │   ├── dashboard.html
│   │   │   ├── delete_job.html
│   │   │   ├── edit_job.html
│   │   │   └── job_detail.html
│   │   ├── registration/
│   │   │   └── login.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── users/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── screenshots/
│   ├── dashboard-overview.webp
│   ├── dashboard-analytics.webp
│   ├── monthly-trend-and-filters.webp
│   └── recent-applications-and-pagination.webp
│
├── venv/
├── db.sqlite3
├── manage.py
└── README.md
```

## Future Improvements

- Email notifications for interview schedules
- Export job application records to Excel or CSV
- Advanced dashboard analytics
- Resume and document attachment support
- Cloud deployment

## Author

**Shravani Shahakar**

- GitHub: https://github.com/shravanishahakar82-lgtm
- LinkedIn: https://www.linkedin.com/in/shravanishahakar/

---

Developed as a portfolio project to demonstrate practical skills in Python, Django, database management, and web application development.