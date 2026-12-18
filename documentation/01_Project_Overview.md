# CareerPilot – Project Overview

## 1. Introduction

CareerPilot is an AI-powered career guidance and personalized learning platform designed to help students and aspiring professionals achieve their career goals.

It allows users to explore different career options, evaluate their existing knowledge through skill-based assessments, identify strengths and weaknesses, and discover the skills they need to improve.

Based on their selected career path, subject interests, and assessment performance, CareerPilot aims to provide personalized learning roadmaps and structured learning experiences.

The platform combines career exploration, skill assessment, skill-gap analysis, personalized learning, interactive assessments, practical exercises, and progress tracking in one application.

**CareerPilot – Discover. Assess. Learn. Grow.**

## 2. Problem Statement

Many students struggle to choose the right career because they are influenced by their friends, social media, family expectations, and other people's career choices. They may not have a clear understanding of their own interests, strengths, weaknesses, or the skills required for different career paths.

Even after choosing a career, students often find it difficult to identify what they should learn next and how to measure their progress.

Traditional learning resources may provide information without evaluating whether learners understand the concepts or can apply them practically.

As a result, students may lose focus, feel confused, or spend time learning skills that do not align with their career goals.

## 3. Proposed Solution

CareerPilot is designed to provide a structured and personalized learning experience for students and aspiring professionals.

Users can select a career path or a subject they want to improve and evaluate their existing knowledge through skill-based assessments.

Based on their assessment performance, the platform aims to identify knowledge gaps and highlight concepts that need improvement.

It will then provide personalized learning roadmaps, structured theoretical content, interactive checkpoints, assessments, quizzes, coding exercises, and progress tracking.

The learning system will guide users through concepts step by step, explain mistakes, evaluate understanding, and encourage practical application.

The ultimate goal is to help users build the knowledge and confidence required to prepare for technical interviews and pursue their desired careers.

## 4. Project Objectives

1. To provide career-based and subject-based learning.
2. To evaluate users' existing knowledge through assessments.
3. To identify knowledge gaps and areas for improvement.
4. To provide personalized learning roadmaps.
5. To offer structured theoretical content and practical examples.
6. To evaluate concept understanding through interactive checkpoints.
7. To provide quizzes and practical coding exercises.
8. To explain incorrect answers and help learners understand their mistakes.
9. To track users' learning progress and performance.
10. To help users prepare for technical interviews.
11. To build a reusable and scalable learning system across different careers and subjects.

## 5. Target Users

CareerPilot is primarily designed for the following users:

1. **College Students:** Students who want to explore career opportunities, evaluate their existing technical knowledge, and develop skills relevant to their chosen career paths.

2. **Fresh Graduates:** Graduates who want to identify their skill gaps, improve their technical knowledge, follow structured learning roadmaps, and prepare for entry-level job interviews.

3. **Self-Learners:** Individuals who want to test their knowledge of specific subjects, identify areas for improvement, and enhance their skills through personalized learning resources and assessments.

## 6. Key Features

### A. Core Platform Features

1. User Authentication and Profile Management
2. Career Exploration
3. Career and Subject Selection
4. Skill Assessment
5. Skill Gap Analysis
6. Personalized Learning Roadmaps
7. Learning Modules and Quizzes
8. Learning Progress Tracking

### B. Smart Learning Experience

CareerPilot aims to provide an interactive learning workflow that helps users understand concepts before evaluating their knowledge.

The proposed learning experience includes:

**1. Structured Theory Learning**

- Detailed explanations for each topic.
- Theory divided into manageable sections.
- Important concepts and definitions.
- Practical examples and code examples.
- Real-world applications.

**2. Interactive Theory Checkpoints**

- Questions after important theory sections.
- Immediate feedback after answering.
- Explanations for incorrect answers.
- Correct answer explanations.
- Additional examples to reinforce concepts.

**3. Final Theory Assessment**

- Questions covering the module's theoretical concepts.
- Randomized questions from an available question bank.
- Configurable passing score.
- Assessment results and answer review.
- Retry support for learners who do not pass.

**4. Main Module Quiz**

- Module-level knowledge evaluation.
- Automatic scoring.
- Configurable passing requirements.
- Detailed question explanations.
- Quiz attempt history.

**5. Coding Challenges**

- Practical programming problems.
- Difficulty-based challenges.
- Starter code and instructions.
- Sample and hidden test cases.
- Automated evaluation through a secure execution environment.
- Feedback explaining failed test cases and mistakes.

**6. Smart Module Completion**

A module should be completed only after the learner satisfies its configured requirements.

These requirements may include:

- Required theory completion.
- Passing the main module quiz.
- Completing the required coding challenges.

Not every module must require coding. Completion requirements will be configurable according to the subject and module.

**7. Learning Progress Tracking**

- Theory completion.
- Assessment performance.
- Quiz results.
- Coding challenge progress.
- Module completion.
- Skill-level progress.
- Overall roadmap progress.

The detailed workflow is documented in:

`documentation/10_Smart_Learning_Experience_Flow.md`

### C. Planned AI Features

1. AI-Powered Learning Recommendations
2. AI-Based Learning Content Generation
3. Personalized Learning Explanations
4. AI Learning Assistance and Tutoring
5. Adaptive Learning Recommendations

AI-generated content and recommendations should be validated before being used in the learning workflow.

### D. Future Features

1. Technical Interview Preparation
2. Certification System
3. Certificate Verification
4. Advanced Learning Analytics
5. Future Mobile Application Support

## 7. Technology Stack

- **Programming Language:** Python
- **Backend Framework:** Django
- **API Development:** Django REST Framework
- **Frontend:** HTML, CSS, JavaScript
- **Database:** PostgreSQL
- **AI Integration:** External AI API (Planned)
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code

## 8. Learning System Architecture

CareerPilot follows a modular learning architecture designed to support reusable content across different careers and subjects.

The proposed learning hierarchy is:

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
Structured Theory Sections
  |
  v
Theory Checkpoints
  |
  v
Final Theory Assessment
  |
  v
Main Module Quiz
  |
  v
Coding Challenges (where applicable)
  |
  v
Module Completion
  |
  v
Skill and Roadmap Progress
```

Learning content should be reusable wherever the same skill or concept is required.

Individual learner progress should remain separate from shared learning content.

## 9. Development Status

CareerPilot is currently under active development.

The following table distinguishes existing implementation work from planned functionality.

| Area | Current Status |
|---|---|
| Django project foundation | Implemented |
| Authentication foundation | Implemented |
| Career and skill structure | Under development |
| Skill assessments and evaluation | Under development |
| Learning roadmap structure | Implemented / evolving |
| Learning content and module structure | Model support implemented |
| Theory sections and examples | Model support added |
| Module completion requirements | Model support added |
| Question explanations and option feedback | Model support added |
| Coding challenge data models | Added |
| Interactive theory checkpoints | Planned |
| Final theory assessment workflow | Planned |
| Secure coding execution | Planned |
| Complete smart learning workflow | In progress |
| AI-powered learning assistance | Planned |
| Certificates and verification | Planned |

*Implementation status describes the current development stage, not a guarantee that every related user-facing workflow is complete.*

## 10. Project Documentation

CareerPilot maintains separate documentation files to describe project requirements, user journeys, system workflows, and implementation decisions.

The documentation folder currently contains:

- `01_Project_Overview.md` – Project introduction, objectives, features, and development status.
- `02_Requirements.md` – Functional and non-functional requirements.
- `03_User_Flow.md` – Overall user journey.
- `04_Career_and_Subject_Selection_Flow.md` – Career and subject selection workflow.
- `05_Assessment_Flow.md` – Assessment process.
- `06_Skill_Gap_Analysis_Flow.md` – Skill-gap analysis workflow.
- `07_Personalized_Learning_Flow.md` – Personalized learning roadmap workflow.
- `08_Quiz_and_progress_Tracking.md` – Quiz and progress tracking workflow.
- `09_Interview_Preparation_Flow.md` – Interview preparation workflow.
- `10_Smart_Learning_Experience_Flow.md` – Structured theory, checkpoints, assessments, coding practice, and module completion workflow.

## 11. Expected Outcome

CareerPilot aims to become a personalized career and learning platform that connects career goals with measurable skill development.

Instead of simply providing learning materials, the platform will guide learners through a structured process:

- Understand their current knowledge.
- Identify areas that need improvement.
- Follow a personalized learning roadmap.
- Study concepts through detailed explanations.
- Test their understanding through checkpoints and assessments.
- Apply knowledge through practical exercises.
- Track progress and improve continuously.

The long-term vision is to create a learning environment where every learner has a clear direction, structured guidance, meaningful feedback, and measurable progress.

---

**CareerPilot – Discover. Assess. Learn. Grow.**