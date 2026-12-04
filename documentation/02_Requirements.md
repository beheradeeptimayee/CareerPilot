# CareerPilot – Software Requirements Specification

## 1. Introduction

### 1.1 Purpose

The purpose of this Software Requirements Specification (SRS) document is to define the functional and non-functional requirements of CareerPilot. It describes the system's expected behavior, features, user roles, technical requirements, and external dependencies. This document will serve as a reference throughout the development, testing, and maintenance of the application.

### 1.2 Scope

CareerPilot is a web-based career guidance and personalized learning platform designed for college students, fresh graduates, and self-learners.

The platform allows users to explore career options, assess their existing knowledge, identify skill gaps, and follow structured learning roadmaps. It also provides learning modules, quizzes, and progress tracking to support continuous skill development.

The platform aims to integrate AI-powered recommendations and learning content generation to provide a more personalized learning experience. It will also support technical interview preparation as part of its future development.

### 1.3 System Description

CareerPilot follows a web-based client-server architecture. Users interact with the application through a web browser, while Django handles backend operations, application logic, and database communication.

PostgreSQL is used to store application data, including user profiles, careers, skills, assessments, learning roadmaps, quizzes, and progress information. Django REST Framework will support API development and future integrations.

---

## 2. Functional Requirements

Functional requirements describe the operations and services that the system must provide.

### FR-01: User Authentication
- The system shall allow users to register and log in.
- The system shall support email verification.
- The system shall allow users to log out securely.
- The system shall provide password management functionality.

### FR-02: Student Profile Management
- The system shall allow users to create and manage their profiles.
- The system shall store relevant student information.
- The system shall allow users to update their profile details.

### FR-03: Career Exploration
- The system shall display available career options.
- The system shall provide career descriptions and required skills.
- The system shall allow users to explore different career paths.

### FR-04: Skill Assessment
- The system shall allow users to take skill-based assessments.
- The system shall evaluate submitted answers.
- The system shall calculate assessment scores.
- The system shall display assessment results.

### FR-05: Skill Gap Analysis
- The system shall analyze assessment results.
- The system shall identify users' strengths and weak areas.
- The system shall highlight skills and concepts that require improvement.

### FR-06: Personalized Learning Roadmaps
- The system shall generate or provide learning roadmaps based on selected career paths and identified skill gaps.
- The system shall organize learning modules in a structured sequence.
- The system shall allow users to view their assigned learning roadmaps.

### FR-07: Learning Modules
- The system shall provide structured learning content.
- The system shall display learning objectives, topics, and resources.
- The system shall allow users to access and complete learning modules.

### FR-08: Quiz Management
- The system shall provide quizzes related to learning modules.
- The system shall evaluate submitted answers.
- The system shall calculate quiz scores.
- The system shall record quiz attempts and results.

### FR-09: Progress Tracking
- The system shall track completed learning modules.
- The system shall maintain users' learning progress.
- The system shall display roadmap and module completion status.

### FR-10: AI-Powered Learning Assistance (Planned)
- The system shall provide personalized learning recommendations.
- The system shall identify learning needs using assessment performance.
- The system shall support AI-generated learning content.

### FR-11: Interview Preparation (Planned)
- The system shall provide technical interview preparation resources.
- The system shall offer career-related practice questions.
- The system shall help users revise important technical concepts.

### FR-12: Certification (Planned)
- The system shall support certificate generation after completion of eligible learning paths.
- The system shall maintain certificate records for users.

---

## 3. Non-Functional Requirements

Non-functional requirements describe the quality attributes and constraints of the application.

### NFR-01: Performance
- The application should respond to normal user requests within a reasonable time.
- Database queries should be optimized to reduce unnecessary processing.
- The system should handle multiple users performing normal operations.

### NFR-02: Security
- User passwords must be securely hashed.
- The system must protect authenticated pages from unauthorized access.
- Users must only be allowed to access their permitted data.
- Sensitive configuration values must be stored using environment variables.
- User input must be validated to reduce security risks.

### NFR-03: Usability
- The application should provide a simple and user-friendly interface.
- Navigation should be consistent across different sections.
- Assessment results and learning progress should be easy to understand.

### NFR-04: Reliability
- The system should maintain accurate user, assessment, and progress records.
- The application should handle invalid inputs and unexpected errors gracefully.
- Database operations should preserve data consistency.

### NFR-05: Maintainability
- The application should follow Django's modular architecture.
- Code should be organized into separate applications based on functionality.
- Functions, models, and APIs should be documented where necessary.

### NFR-06: Scalability
- The application architecture should support future feature additions.
- The system should allow additional careers, skills, assessments, and learning resources.
- API-based development should support future integrations.

### NFR-07: Compatibility
- The application should work on modern web browsers.
- The interface should support commonly used desktop and mobile screen sizes.

---

## 4. User Roles and Permissions

CareerPilot will primarily support two user roles.

### 4.1 Student/User

The student is the primary user of the platform.

**Permissions:**
- Register and log in.
- Manage personal profile information.
- Explore careers and subjects.
- Take skill assessments.
- View assessment results and skill gaps.
- Access personalized learning roadmaps.
- Study learning modules.
- Attempt quizzes.
- Track learning progress.
- Access available learning resources.

### 4.2 Administrator

The administrator is responsible for managing platform data and operations.

**Permissions:**
- Manage user accounts.
- Add, update, and manage career categories.
- Manage careers and associated skills.
- Create and manage assessments and questions.
- Manage learning roadmaps and modules.
- Create and manage quizzes and learning content.
- Monitor application data through the administrative interface.

---

## 5. System Requirements

### 5.1 Software Requirements

| Component | Technology |
|---|---|
| Operating System | Windows / Linux / macOS |
| Programming Language | Python |
| Backend Framework | Django |
| API Framework | Django REST Framework |
| Frontend | HTML, CSS, JavaScript |
| Database | PostgreSQL |
| Database Driver | Psycopg |
| Version Control | Git and GitHub |
| Code Editor | Visual Studio Code |
| Web Browser | Google Chrome or other modern browsers |

### 5.2 Hardware Requirements

The following are suggested development environment requirements:

- Processor: Dual-core processor or higher.
- RAM: Minimum 4 GB; 8 GB recommended.
- Storage: At least 5 GB of available storage.
- Internet Connection: Required for package installation, external integrations, and online resources.

---

## 6. External Dependencies

CareerPilot may depend on the following external tools and services:

### 6.1 AI API Integration (Planned)
An external AI API may be integrated to generate personalized learning recommendations, learning materials, and other AI-assisted features.

### 6.2 Email Service
An email service is required for account verification and password-related email notifications.

### 6.3 PostgreSQL Database
PostgreSQL is required for storing and managing application data.

### 6.4 Third-Party Learning Resources
External documentation, tutorials, and learning resources may be linked to provide additional learning materials.

### 6.5 Internet Connectivity
An active internet connection is required for accessing the web application and its external services.