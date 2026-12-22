# CareerPilot AI – AI-Powered Career Assistant

CareerPilot AI is an intelligent career assistance platform designed to help job seekers improve their resumes, evaluate their ATS compatibility, identify skill gaps, and prepare for technical interviews.

The application analyzes uploaded resumes and provides personalized recommendations to help candidates improve their professional profiles and career readiness.

## ✨ Features

### 1. Resume Analysis
- Upload resumes in PDF format.
- Generate an ATS compatibility score.
- Evaluate resume quality and provide a detailed breakdown.
- Identify strengths, weaknesses, and improvement areas.

### 2. Job Description Matching
- Compare resumes with job descriptions.
- Calculate job compatibility scores.
- Identify matching and missing skills.
- Provide suggestions to improve job relevance.

### 3. Career Recommendations
- Recommend suitable job roles based on resume skills.
- Identify missing technical skills.
- Generate personalized learning roadmaps.
- Suggest improvements to increase resume effectiveness.

### 4. AI Resume Improvement
- Provide resume rewriting suggestions.
- Recommend improvements to resume content.
- Highlight areas that need optimization.

### 5. Mock Interview Preparation
- Support 25+ technical and professional roles.
- Provide role-specific interview questions.
- Display ideal answers for practice.
- Evaluate interview responses and generate feedback.

### 6. User Authentication
- User registration and login.
- Password hashing for secure credential storage.
- Password reset functionality.
- Database-backed user management.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Application | Existing ResumeIQ application interface |
| Resume Processing | PDF Parsing |
| AI / NLP | Resume Analysis and Skill Extraction |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | bcrypt |
| Data Storage | JSON datasets |
| Version Control | Git and GitHub |

## 📂 Project Structure

```text
CareerPilot-AI/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── ats/
├── auth/
├── database/
├── datasets/
│   └── interview_answers/
├── resume_parser/
├── utils/
│
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or later (use a version compatible with the project dependencies).
- Git.
- PostgreSQL, if using the authentication database.

### Step 1: Clone the repository

```bash
git clone https://github.com/Deekshitha-2703/CareerPilot-AI.git
```

### Step 2: Navigate to the project directory

```bash
cd CareerPilot-AI
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure environment variables

Create a `.env` file and configure the required database connection details and application credentials.

Do not upload `.env` or expose passwords, API keys, or secret credentials.

### Step 7: Initialize the database

Run the database initialization script:

```bash
python database/init_db.py
```

### Step 8: Run the application

```bash
streamlit run app.py
```
## 📸 Application Screenshots

### 1. Dashboard
![Dashboard](screenshots/Dashboard.png)

### 2. Resume Update
![Resume Update](screenshots/Resume_update.png)

### 3. Career Roadmap
![Career Roadmap](screenshots/Road_map.png)

### 4. Mock Interview
![Mock Interview](screenshots/Mock_interview.png)
## 🎯 Project Objective

The main objective of CareerPilot AI is to simplify the job preparation process by combining resume evaluation, ATS optimization, career recommendations, and interview preparation into a single platform.

It aims to help job seekers understand their strengths, identify skill gaps, and improve their chances of becoming job-ready.

## 👩‍💻 Developer

**Deekshitha**

GitHub:https://github.com/Deekshitha-2703

Project Repository: https://github.com/Deekshitha-2703/CareerPilot-AI