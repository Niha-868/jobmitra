# Mana Jobs - First Project

Mana Jobs is a beginner-friendly job search web application built using Flask, HTML, and CSS.

This is the first version (MVP) of the project created to learn:
- Web development
- Flask backend
- Frontend and backend integration
- API integration
- Dynamic job rendering

The application allows users to search for jobs using job titles and locations.

---

# Features

- Search jobs by title
- Search jobs by location
- Display jobs dynamically
- Job cards with company and location details
- Apply link for each job
- Simple and clean UI
- Responsive design

---

# Tech Stack

## Frontend
- HTML
- CSS

## Backend
- Python
- Flask

## External API
- Himalayas Jobs API

---

# Project Structure

```bash
mana_jobs/
│
├── app.py
│
├── templates/
│     └── index.html
│
├── static/
│     └── style.css
│
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/mana-jobs.git
```

---

## 2. Open Project Folder

```bash
cd mana-jobs
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

---

## 4. Install Required Packages

```bash
pip install flask requests
```

---

# Run Project

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

# How It Works

1. User enters job title and location
2. Flask receives form data
3. Flask sends request to Himalayas Jobs API
4. API returns job data
5. Flask sends data to HTML template
6. Jobs are displayed as job cards

---

# Example Searches

- python
- developer
- designer
- data entry

---

# Future Improvements

- Education-based job filtering
- Telugu language support
- Rural jobs database
- Voice search
- Mobile app version
- Admin dashboard
- Local employer job posting

---

# License

This project is created for learning and educational purposes.
