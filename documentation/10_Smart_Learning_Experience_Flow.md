# 10. Smart Learning Experience Flow

## 1. Overview

CareerPilot aims to provide a structured, interactive, and personalized learning experience instead of simply displaying learning materials and quizzes.

The Smart Learning Experience will guide learners through theory, concept-based checkpoints, assessments, quizzes, and coding practice.

The system will help learners understand concepts before testing their knowledge and applying what they have learned.

This learning workflow is intended to be reusable across all careers, skills, and learning modules.

## 2. Objectives

The Smart Learning Experience aims to:

- Provide detailed and structured theoretical content.
- Divide large topics into manageable learning sections.
- Include practical examples for better understanding.
- Evaluate understanding through interactive checkpoints.
- Explain incorrect answers instead of showing only the correct answer.
- Conduct a final theory assessment.
- Unlock quizzes and coding challenges after theory requirements are completed.
- Track individual learning progress.
- Prevent learners from completing modules without meeting their configured requirements.

## 3. Learner Journey

The proposed learning workflow:

```text
Select Career
     |
     v
Select Skill
     |
     v
Open Learning Module
     |
     v
Read Structured Theory
     |
     v
Study Examples
     |
     v
Complete Theory Checkpoints
     |
     v
Review Incorrect Answers
     |
     v
Take Final Theory Assessment
     |
     v
Pass Theory Assessment
     |
     v
Unlock Main Module Quiz
     |
     v
Complete Coding Challenges
     |
     v
Meet Module Completion Requirements
     |
     v
Complete Learning Module
     |
     v
Update Roadmap Progress
```

## 4. Structured Theory Learning

Each learning module should provide detailed theoretical content.

Theory content should be divided into sections so learners can study one concept at a time.

Each section may contain:

- Section title
- Concept explanation
- Important points
- Syntax or definitions, where applicable
- Practical examples
- Code examples, where applicable
- Common mistakes
- Real-world applications

### Example

Module: Python Functions

Possible theory sections:

1. Introduction to Functions
2. Defining Functions
3. Function Parameters
4. Return Statements
5. Default Arguments
6. Keyword Arguments
7. Variable-Length Arguments
8. Lambda Functions

Each section should contain explanations and relevant examples.

## 5. Interactive Theory Checkpoints

After important theory sections, learners should answer checkpoint questions.

The purpose is to evaluate understanding before moving forward.

### Checkpoint Workflow

```text
Read Theory Section
       |
       v
Answer Checkpoint Question
       |
       v
Evaluate Answer
       |
       +------------------+
       |                  |
       v                  v
    Correct             Incorrect
       |                  |
       v                  v
 Positive Feedback   Explain Mistake
       |                  |
       |                  v
       |             Show Correct Answer
       |                  |
       |                  v
       |             Explain Concept
       |                  |
       |                  v
       |             Provide Example
       |                  |
       +--------+---------+
                |
                v
        Continue Learning
```

### Feedback Requirements

For an incorrect answer, the system should explain:

- Why the selected answer is incorrect.
- Which answer is correct.
- Why the correct answer is appropriate.
- The underlying concept.
- A relevant example.

For a correct answer, the system should provide confirmation and a brief explanation.

The learner should be able to review the concept before proceeding.

## 6. Final Theory Assessment

After completing the required theory sections and checkpoints, learners will take a final theory assessment.

### Proposed Rules

- Questions should cover the important concepts from the module.
- Questions should be selected or randomized from an available question bank.
- Different question types may be supported.
- The assessment should display the final score.
- A suggested passing score is 70%.
- Learners who do not pass should be able to review their mistakes and retry.

### Assessment Flow

```text
Complete Theory Sections
          |
          v
Complete Checkpoints
          |
          v
Start Final Assessment
          |
          v
Submit Answers
          |
          v
Calculate Score
          |
          v
       Passed?
       /    \
     Yes     No
      |       |
      v       v
 Unlock    Review Mistakes
 Practice      |
      |        v
      |      Retry
      |
      v
 Continue Learning
```

The passing score should be configurable rather than permanently hardcoded.

## 7. Main Quiz

After the theory requirements are satisfied, the main module quiz becomes available.

The quiz should evaluate the learner's understanding of the complete module.

It should support:

- Multiple-choice questions.
- Automatic evaluation.
- Configurable passing scores.
- Attempt history.
- Correct and incorrect answer review.
- Detailed question explanations.
- Concept explanations and examples.

Theory checkpoints and the main module quiz serve different purposes:

- Checkpoints evaluate understanding during learning.
- The final theory assessment evaluates theoretical knowledge.
- The main quiz provides an additional module-level evaluation.

## 8. Coding Challenges

For technical subjects, modules may include coding challenges.

Each challenge should contain:

- Challenge title.
- Problem description.
- Instructions.
- Difficulty level.
- Starter code, where applicable.
- Sample input and output.
- Hidden test cases.
- Expected output.

### Coding Evaluation

The system should evaluate submitted code against configured test cases.

Feedback should include:

- Number of passed test cases.
- Number of failed test cases.
- Expected output.
- Actual output, where appropriate.
- Explanation of the error.
- Suggestions for improvement.

### Security Requirement

User-submitted code must never execute directly inside the Django application process.

A secure isolated execution environment is required, with appropriate restrictions on execution time, memory, file access, and network access.

A sandbox or trusted code execution service will be evaluated before implementing this feature.

## 9. Smart Module Completion

A learner should not be able to complete a module simply by clicking a completion button.

Module completion should depend on the requirements configured for that module.

### Proposed Completion Requirements

| Requirement | Description |
|---|---|
| Theory | Required theory sections and assessments completed |
| Quiz | Main module quiz passed |
| Coding | Required coding challenges passed |

Each module should be able to configure whether theory, quiz, and coding requirements are mandatory.

The system should calculate completion using the configured requirements.

For example:

```text
Theory Required: Yes
Quiz Required: Yes
Coding Required: Yes

Theory Completed: Yes
Quiz Passed: Yes
Required Coding Challenges Passed: No

Module Completed: No
```

Once all configured requirements are satisfied, the module can be marked as completed.

Modules that do not require coding should not be blocked by coding requirements.

## 10. Progress Tracking

CareerPilot should track learning progress at multiple levels.

### Module Level

- Theory completion.
- Checkpoint progress.
- Final theory assessment result.
- Quiz attempts and results.
- Coding challenge completion.
- Overall module status.

### Skill Level

- Completed modules.
- Total modules.
- Skill progress percentage.

### Roadmap Level

- Completed skills.
- Overall roadmap progress.
- Remaining learning modules.
- Learning status.

Progress should be calculated from actual completed activities rather than arbitrary completion clicks.

## 11. Database Design Overview

The existing application already contains learning and assessment models.

The following models provide part of the foundation for this feature:

### Existing Model Support

**LearningContent**
- Stores reusable learning content.
- Includes theory sections.
- Includes examples.

**LearningModule**
- Connects learning content to a module.
- Defines whether theory, quiz, and coding are required.
- Defines the minimum number of required coding challenges.

**UserModuleProgress**
- Stores learner module progress.
- Includes a theory completion timestamp.

**QuizQuestion**
- Stores question explanations.
- Includes concept explanations and examples.

**QuizOption**
- Supports option-specific feedback.

**CodingChallenge**
- Stores coding challenge details.

**CodingTestCase**
- Stores challenge test cases.

**CodingSubmission**
- Stores submitted code and evaluation results.

### Future Model Requirements

Additional models and relationships may be introduced for:

- Theory checkpoint questions.
- User checkpoint attempts.
- Section-level learning progress.
- Final theory assessment attempts.
- Theory assessment results.

The final database design should support reusable learning content while keeping individual learner progress separate.

## 12. Implementation Phases

The feature will be developed incrementally.

| Phase | Feature | Status |
|---|---|---|
| 1 | Learning content structure | Model support added |
| 2 | Module completion requirements | Model support added |
| 3 | Question explanations and option feedback | Model support added |
| 4 | Coding challenge data models | Model support added |
| 5 | Theory section display | Planned |
| 6 | Interactive theory checkpoints | Planned |
| 7 | Final theory assessment | Planned |
| 8 | Smart quiz unlocking | Planned |
| 9 | Secure coding execution | Planned |
| 10 | Complete module completion workflow | In progress |

## 13. Testing and Acceptance Criteria

The feature should be considered ready only after the following scenarios have been tested:

1. Learners can access and read structured theory content.
2. Theory sections display their examples correctly.
3. Checkpoint questions evaluate answers correctly.
4. Incorrect answers display meaningful explanations.
5. Learners can review concepts and retry questions.
6. Final theory assessments calculate scores correctly.
7. Learners cannot unlock restricted activities before satisfying theory requirements.
8. Main quizzes evaluate and record attempts correctly.
9. Coding submissions are evaluated in a secure environment.
10. Failed coding test cases provide useful feedback.
11. Module completion respects configured requirements.
12. Skill and roadmap progress update correctly.

## 14. Design Principles

The Smart Learning Experience should follow these principles:

- Reusability: The same learning workflow should work across different careers and subjects.
- Clarity: Concepts should be explained in simple, structured language.
- Feedback: Every evaluation should help learners understand their mistakes.
- Flexibility: Requirements should be configurable for different module types.
- Security: Code execution must be isolated and restricted.
- Accuracy: Progress should reflect completed learning activities.
- Maintainability: Learning logic should be separated from presentation logic wherever practical.

## 15. Expected Outcome

The Smart Learning Experience will transform CareerPilot from a platform that simply provides learning resources into a guided learning environment.

Learners will be able to study concepts, check their understanding, evaluate their knowledge, practice what they have learned, and track their progress through personalized learning roadmaps.

**CareerPilot — Discover. Assess. Learn. Grow.**