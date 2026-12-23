# JobTrack – Smart Job Application Management System

A web-based job application tracking system built with **Python and Django** to help users organize applications, monitor recruitment progress, and manage their job search efficiently.

JobTrack provides a centralized dashboard with application statistics, interactive visualizations, and tools to manage the complete job application lifecycle.

## Key Features

- **User Authentication:** Secure registration, login, and logout.
- **Application Management:** Create, view, update, and delete job applications.
- **Application Tracking:** Monitor progress across eight stages:
  - Wishlist
  - Applied
  - Pending
  - Online Assessment
  - Interview
  - Selected
  - Rejected
  - Withdrawn
- **Search Functionality:** Search applications by company, job role, and location.
- **Advanced Filtering:** Filter applications by status and employment type.
- **Dashboard Analytics:** View application statistics and track job search activity.
- **Data Visualization:** Interactive charts for application status, job type distribution, and monthly application trends.
- **Pagination:** Navigate application records efficiently.
- **Form Validation:** Validate user inputs while creating and updating applications.
- **Application Details:** Maintain salary information, application dates, interview schedules, job links, and notes.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Data Visualization | Chart.js |
| Development Environment | Visual Studio Code |
| Version Control | Git, GitHub |

## Application Workflow

1. Register or log in to the application.
2. Add job opportunities with company and role details.
3. Update application status as the recruitment process progresses.
4. Search and filter applications based on different criteria.
5. Monitor application statistics and trends through the dashboard.

## Project Structure

```text
JobTrack/
│
├── config/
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
│   │   └── registration/
│   │       └── login.html
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── users/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── screenshots/
│   ├── Dashboard 1.png
│   ├── Dashboard 2.png
│   ├── Dashboard 3.png
│   ├── Dashboard 4.png
│   └── Dashboard 5.png
│
├── .gitignore
├── manage.py
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.x
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/shravanishahakar82-lgtm/JobTrack-Smart-Job-Application-Tracker.git
cd JobTrack-Smart-Job-Application-Tracker
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install Dependencies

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

Open the application at:

`http://127.0.0.1:8000/`

## Future Enhancements

- Email notifications for interview schedules and follow-ups.
- Export application records to CSV or Excel.
- Advanced analytics and reporting.
- Resume and document attachment support.
- Cloud deployment.

## Author

**Shravani Shahakar**

- GitHub: [github.com/shravanishahakar82-lgtm](https://github.com/shravanishahakar82-lgtm)
- LinkedIn: [linkedin.com/in/shravanishahakar](https://www.linkedin.com/in/shravanishahakar/)

---

## Application Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/Dashboard%201.png)

### Dashboard Analytics
![Dashboard Analytics](screenshots/Dashboard%202.png)

### Application Statistics
![Application Statistics](screenshots/Dashboard%203.png)

### Recent Applications
![Recent Applications](screenshots/Dashboard%204.png)

### Application Management
![Application Management](screenshots/Dashboard%205.png)
