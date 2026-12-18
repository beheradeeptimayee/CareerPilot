# 🚀 CareerPilot

### Discover. Assess. Learn. Grow.

**CareerPilot** is an AI-powered career guidance and personalized learning platform built to help students and aspiring professionals identify their skills, discover knowledge gaps, follow structured learning roadmaps, and prepare for their desired careers.

The platform connects career exploration, skill assessments, personalized learning, practical exercises, and progress tracking in one application.

---

## 📌 Project Overview

Choosing a career is only the beginning. Learners also need to understand which skills are required, evaluate their current knowledge, identify areas for improvement, and decide what to learn next.

CareerPilot aims to simplify this journey through:

- Career and subject exploration.
- Skill-based assessments.
- Skill-gap analysis.
- Personalized learning roadmaps.
- Structured theory and practical learning.
- Interactive checkpoints and quizzes.
- Coding challenges.
- Learning progress tracking.
- AI-assisted learning support (planned).

The goal is to provide a guided learning experience rather than simply displaying courses and learning materials.

---

## 🎯 Project Objectives

- Help learners explore suitable technology career paths.
- Evaluate existing knowledge through structured assessments.
- Identify strengths and knowledge gaps.
- Generate personalized learning roadmaps.
- Provide detailed theoretical explanations and examples.
- Evaluate concept understanding through interactive checkpoints.
- Provide quizzes and practical coding exercises.
- Explain mistakes and help learners improve.
- Track learning progress at module, skill, and roadmap levels.
- Support technical interview preparation.

---

## ✨ Key Features

### 1. User Authentication and Profile Management

- User registration and login.
- Email verification.
- Password hashing.
- Session-based authentication.
- Learner profile management.

### 2. Career Exploration

- Browse available career paths.
- Explore career descriptions.
- View skills associated with careers.
- Select career or subject learning goals.

### 3. Skill Assessment

- Structured assessments.
- Questions and answer options.
- Assessment attempts and answer submission.
- Automatic evaluation.
- Skill-wise assessment results.

### 4. Skill Gap Analysis

CareerPilot aims to compare a learner's current proficiency with the skills required for a selected career.

The analysis will help identify:

- Existing strengths.
- Skills requiring improvement.
- Knowledge gaps.
- Recommended learning priorities.

### 5. Personalized Learning Roadmaps

Learning roadmaps are designed to organize learning activities according to career goals and skill requirements.

A roadmap can contain:

- Skills.
- Learning modules.
- Learning content.
- Quizzes.
- Practical exercises.
- Progress information.

### 6. Smart Learning Experience

CareerPilot is being designed around a structured learning workflow.

**Structured Theory Learning**
- Detailed explanations.
- Topic-wise theory sections.
- Practical examples.
- Code examples where applicable.

**Interactive Theory Checkpoints**
- Questions after important concepts.
- Immediate answer feedback.
- Explanations for incorrect answers.
- Correct answer explanations.
- Examples to reinforce understanding.

**Final Theory Assessment**
- Module-level theory evaluation.
- Randomized questions from an available question bank.
- Configurable passing score.
- Review and retry support.

**Main Module Quiz**
- Knowledge evaluation.
- Automatic scoring.
- Configurable passing requirements.
- Detailed answer explanations.

**Coding Challenges**
- Programming problems.
- Difficulty levels.
- Starter code and instructions.
- Sample and hidden test cases.
- Automated evaluation through a secure execution environment (planned).

**Smart Module Completion**

A module's completion will depend on its configured learning requirements, such as:

- Theory completion.
- Passing the main quiz.
- Completing required coding challenges.

The system is intended to prevent learners from completing modules simply by clicking a completion button.

### 7. Learning Progress Tracking

CareerPilot aims to track:

- Theory completion.
- Assessment performance.
- Quiz attempts and results.
- Coding challenge progress.
- Module completion.
- Skill progress.
- Overall roadmap progress.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| API Framework | Django REST Framework |
| Frontend | HTML5, CSS3, JavaScript |
| Database | PostgreSQL |
| AI Integration | External AI API (planned) |
| Version Control | Git and GitHub |
| IDE | Visual Studio Code |

---

## 🏗️ Application Architecture

CareerPilot follows a modular Django architecture.

The main application areas include:

| Application / Area | Responsibility |
|---|---|
| `accounts` | User authentication and account management |
| `core` | Core pages and application functionality |
| `careers` | Career, category, and skill management |
| `assessments` | Skill assessments and evaluation |
| `roadmaps` | Personalized roadmaps and learning modules |
| `quizzes` | Quizzes, questions, coding challenges, and submissions |
| `progress` | Learning progress functionality |

The project also uses:

- Project-level templates.
- Static CSS, JavaScript, and image assets.
- Django ORM for database operations.
- Environment variables for sensitive configuration.

*The architecture may evolve as additional features are implemented.*

---

## 🔄 Learning Workflow

The planned end-to-end learner journey:

```text
Register / Login
       |
       v
Complete Learner Profile
       |
       v
Select Career or Subject
       |
       v
Explore Required Skills
       |
       v
Take Skill Assessment
       |
       v
View Assessment Results
       |
       v
Identify Skill Gaps
       |
       v
Generate Learning Roadmap
       |
       v
Open Learning Module
       |
       v
Study Structured Theory
       |
       v
Complete Theory Checkpoints
       |
       v
Pass Final Theory Assessment
       |
       v
Complete Main Quiz
       |
       v
Practice Coding Challenges
       |
       v
Complete Module Requirements
       |
       v
Update Skill and Roadmap Progress
```

---

## 📚 Smart Learning Architecture

The learning system is intended to be reusable across different careers, subjects, and skills.

```text
Career
  |
  v
Skills
  |
  v
Learning Roadmap
  |
  v
Learning Modules
  |
  v
Theory Sections
  |
  v
Theory Checkpoints
  |
  v
Final Theory Assessment
  |
  v
Main Quiz
  |
  v
Coding Challenges
  |
  v
Module Completion
  |
  v
Roadmap Progress
```

Shared learning content and individual learner progress are designed to remain separate.

For more details, see:

`documentation/10_Smart_Learning_Experience_Flow.md`

---

## 🎨 UI and Design

CareerPilot follows a Dark Premium design direction.

| Purpose | Color |
|---|---|
| Background | `#0F172A` |
| Cards / Secondary | `#1E293B` |
| Primary | `#8B5CF6` |
| Accent | `#A78BFA` |
| Main Text | `#F8FAFC` |
| Secondary Text | `#CBD5E1` |
| Border | `#334155` |

The design aims to provide a consistent experience across authentication, dashboards, career exploration, assessments, learning modules, and progress pages.

---

## 📂 Project Documentation

The `documentation/` directory contains the project's requirements and workflow documentation.

| Document | Description |
|---|---|
| `01_Project_Overview.md` | Project introduction, objectives, features, and status |
| `02_Requirements.md` | Functional and non-functional requirements |
| `03_User_Flow.md` | Overall user journey |
| `04_Career_and_Subject_Selection_Flow.md` | Career and subject selection |
| `05_Assessment_Flow.md` | Assessment workflow |
| `06_Skill_Gap_Analysis_Flow.md` | Skill-gap analysis |
| `07_Personalized_Learning_Flow.md` | Personalized roadmap workflow |
| `08_Quiz_and_progress_Tracking.md` | Quiz and progress tracking |
| `09_Interview_Preparation_Flow.md` | Interview preparation |
| `10_Smart_Learning_Experience_Flow.md` | Theory, checkpoints, assessments, coding, and completion |

---

## 🚧 Development Status

CareerPilot is actively under development.

| Feature | Status |
|---|---|
| Django project foundation | Implemented |
| Authentication foundation | Implemented |
| Career and skill structure | Under development |
| Assessment models and evaluation | Under development |
| Learning roadmap structure | Implemented / evolving |
| Learning content and module models | Implemented |
| Theory sections and examples fields | Implemented |
| Module completion requirement fields | Implemented |
| Question explanation and option feedback fields | Implemented |
| Coding challenge data models | Implemented |
| Interactive theory checkpoints | Planned |
| Final theory assessment workflow | Planned |
| Secure coding execution | Planned |
| Complete Smart Learning Experience | In progress |
| AI-powered learning assistance | Planned |
| Certificates and verification | Planned |

**Note:** Implemented model support does not necessarily mean the complete user-facing feature is available.

---

## ⚙️ Getting Started

### Prerequisites

Install the following:

- Python 3.13+
- Django 5.2+
- PostgreSQL
- Git
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/beheradeeptimayee/CareerPilot.git
```

### 2. Navigate to the Project

```bash
cd CareerPilot
```

### 3. Create and Activate a Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=careerpilot_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

Use the actual environment variable names expected by your Django settings.

**Important:** Never commit `.env` or expose database passwords, secret keys, email credentials, or API keys.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run Django System Checks

```bash
python manage.py check
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open the application:

`http://127.0.0.1:8000/`

---

## 🧪 Testing

Before committing a feature, run:

```bash
python manage.py check
```

Run migrations when models change:

```bash
python manage.py makemigrations
python manage.py migrate
```

Test the relevant functionality manually and verify:

- Valid and invalid user flows.
- Authentication and permissions.
- Assessment scoring.
- Learning progress updates.
- Module completion requirements.
- Error handling.

---

## 🔀 Git Workflow

CareerPilot uses Git and GitHub for version control.

Check changes:

```bash
git status
```

Stage intended files:

```bash
git add .
```

Commit:

```bash
git commit -m "Describe the completed feature"
```

Push:

```bash
git push origin main
```

Use meaningful commit messages and avoid committing backup files, environment files, credentials, or generated database files.

---

## 🔐 Security Considerations

- Store secrets in environment variables.
- Never commit `.env` files.
- Use Django's password hashing and authentication mechanisms.
- Protect authenticated views and user-specific records.
- Validate user input.
- Restrict access to learner data.
- Execute submitted coding challenges only through a secure isolated environment.

---

## 🗺️ Future Enhancements

- AI-powered personalized learning assistance.
- AI-generated learning content and practice questions.
- Adaptive assessments.
- Secure automated coding evaluation.
- Technical interview preparation.
- Certificates and verification.
- Learning analytics.
- Gamification and achievements.
- Notifications.
- REST API expansion.
- Future Android and iOS application support.

---

## 👩‍💻 Developer

**Deepti Mayee Behera**

B.Tech – Computer Science and Engineering

CareerPilot is being developed as a learning and portfolio project focused on:

- Python and Django backend development.
- Database design and PostgreSQL.
- Assessment and evaluation systems.
- Personalized learning architecture.
- REST API development.
- AI integration.

---

## 📄 License

This project is currently developed for educational, learning, and portfolio purposes.

---

### ⭐ CareerPilot

**Discover. Assess. Learn. Grow.**

Built with ❤️ using Python, Django, and PostgreSQL.