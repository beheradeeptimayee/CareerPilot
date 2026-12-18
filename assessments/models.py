
from django.db import models
from django.contrib.auth.models import User

from careers.models import Career, Skill


# ============================================================
# 1. ASSESSMENT
# ============================================================

class Assessment(models.Model):

    career = models.ForeignKey(
        Career,
        on_delete=models.CASCADE,
        related_name="assessments"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(default=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


# ============================================================
# 2. ASSESSMENT BLUEPRINT
# ============================================================

class AssessmentBlueprint(models.Model):

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("READY", "Ready"),
        ("USED", "Used"),
    ]

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="blueprints"
    )
    version = models.PositiveIntegerField(default=1)
    total_questions = models.PositiveIntegerField(default=20)
    duration_minutes = models.PositiveIntegerField(default=20)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="DRAFT"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["assessment", "version"],
                name="uniq_blueprint_assess_version"
            )
        ]

    def __str__(self):
        return f"{self.assessment.title} - Version {self.version}"


# ============================================================
# 3. BLUEPRINT SKILL
# ============================================================

class BlueprintSkill(models.Model):

    blueprint = models.ForeignKey(
        AssessmentBlueprint,
        on_delete=models.CASCADE,
        related_name="blueprint_skills"
    )
    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name="blueprint_skills"
    )
    question_count = models.PositiveIntegerField(default=3)
    priority = models.PositiveIntegerField(default=1)
    difficulty_distribution = models.JSONField(
        default=dict,
        blank=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["blueprint", "skill"],
                name="uniq_blueprint_skill"
            )
        ]

    def __str__(self):
        return f"{self.blueprint} - {self.skill.name}"


# ============================================================
# 4. QUESTION GENERATION BATCH
# ============================================================

class QuestionGenerationBatch(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("GENERATING", "Generating"),
        ("VALIDATING", "Validating"),
        ("AWAITING_REVIEW", "Awaiting Review"),
        ("COMPLETED", "Completed"),
        ("FAILED", "Failed"),
    ]

    blueprint = models.ForeignKey(
        AssessmentBlueprint,
        on_delete=models.PROTECT,
        related_name="generation_batches"
    )

    requested_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="question_generation_batches"
    )

    model_name = models.CharField(max_length=100, blank=True)
    prompt_version = models.CharField(max_length=50, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    total_generated = models.PositiveIntegerField(default=0)
    total_valid = models.PositiveIntegerField(default=0)
    total_rejected = models.PositiveIntegerField(default=0)

    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return (
            f"Batch {self.id} - "
            f"{self.blueprint.assessment.title}"
        )


# ============================================================
# 5. QUESTION
# ============================================================

class Question(models.Model):

    QUESTION_TYPE_CHOICES = [
        ("MCQ", "Multiple Choice"),
        ("OPEN_ENDED", "Open Ended"),
        ("CODE", "Coding"),
    ]

    DIFFICULTY_CHOICES = [
        ("EASY", "Easy"),
        ("MEDIUM", "Medium"),
        ("HARD", "Hard"),
    ]

    SOURCE_CHOICES = [
        ("AI", "AI Generated"),
        ("ADMIN", "Admin Created"),
        ("MANUAL", "Legacy Manual"),
        ("IMPORTED", "Imported"),
    ]

    REVIEW_STATUS_CHOICES = [
        ("PENDING_REVIEW", "Pending Review"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    ]

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name="assessment_questions"
    )

    generation_batch = models.ForeignKey(
        QuestionGenerationBatch,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="generated_questions"
    )

    question_text = models.TextField()

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPE_CHOICES,
        default="MCQ"
    )

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default="MEDIUM"
    )

    marks = models.PositiveIntegerField(default=1)
    order = models.PositiveIntegerField(default=1)

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default="AI"
    )

    ai_generated = models.BooleanField(default=True)

    review_status = models.CharField(
        max_length=20,
        choices=REVIEW_STATUS_CHOICES,
        default="PENDING_REVIEW"
    )

    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_assessment_questions"
    )

    reviewed_at = models.DateTimeField(null=True, blank=True)

    rejection_reason = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question_text[:80]


# ============================================================
# 6. QUESTION OPTION
# ============================================================

class QuestionOption(models.Model):

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options"
    )

    option_text = models.CharField(max_length=500)

    is_correct = models.BooleanField(default=False)

    order = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.option_text


# ============================================================
# 7. ASSESSMENT ATTEMPT
# ============================================================

class AssessmentAttempt(models.Model):

    STATUS_CHOICES = [
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
        ("ABANDONED", "Abandoned"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="assessment_attempts"
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    started_at = models.DateTimeField(auto_now_add=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="IN_PROGRESS"
    )

    total_score = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.assessment.title}"


# ============================================================
# 8. ASSESSMENT ATTEMPT QUESTION
# ============================================================

class AssessmentAttemptQuestion(models.Model):

    attempt = models.ForeignKey(
        AssessmentAttempt,
        on_delete=models.CASCADE,
        related_name="assigned_questions"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.PROTECT,
        related_name="attempt_assignments"
    )

    order = models.PositiveIntegerField()

    question_snapshot = models.JSONField(default=dict)

    options_snapshot = models.JSONField(default=list)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]

        constraints = [
            models.UniqueConstraint(
                fields=["attempt", "question"],
                name="uniq_attempt_question"
            ),
            models.UniqueConstraint(
                fields=["attempt", "order"],
                name="uniq_attempt_question_order"
            ),
        ]

    def __str__(self):
        return (
            f"Attempt {self.attempt_id} - "
            f"Question {self.question_id}"
        )


# ============================================================
# 9. ASSESSMENT ANSWER
# ============================================================

class AssessmentAnswer(models.Model):

    attempt = models.ForeignKey(
        AssessmentAttempt,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="assessment_answers"
    )

    selected_option = models.ForeignKey(
        QuestionOption,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="selected_answers"
    )

    text_answer = models.TextField(blank=True)

    is_correct = models.BooleanField(null=True, blank=True)

    marks_awarded = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True
    )

    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["attempt", "question"],
                name="uniq_attempt_answer_question"
            )
        ]

    def __str__(self):
        return (
            f"{self.attempt.user.username} - "
            f"Question {self.question.id}"
        )


# ============================================================
# 10. AI EVALUATION
# ============================================================

class AIEvaluation(models.Model):

    EVALUATION_STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("COMPLETED", "Completed"),
        ("FAILED", "Failed"),
    ]

    answer = models.OneToOneField(
        AssessmentAnswer,
        on_delete=models.CASCADE,
        related_name="ai_evaluation"
    )

    evaluation_status = models.CharField(
        max_length=20,
        choices=EVALUATION_STATUS_CHOICES,
        default="PENDING"
    )

    score = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True
    )

    feedback = models.TextField(blank=True)
    strengths = models.TextField(blank=True)
    weaknesses = models.TextField(blank=True)

    model_name = models.CharField(max_length=100, blank=True)

    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI Evaluation - Answer {self.answer.id}"


# ============================================================
# 11. SKILL RESULT
# ============================================================

class SkillResult(models.Model):

    attempt = models.ForeignKey(
        AssessmentAttempt,
        on_delete=models.CASCADE,
        related_name="skill_results"
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name="assessment_results"
    )

    score = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0
    )

    proficiency_level = models.CharField(max_length=50)

    questions_attempted = models.PositiveIntegerField(default=0)

    questions_correct = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.attempt.user.username} - {self.skill.name}"


# ============================================================
# 12. PROFICIENCY LEVEL
# ============================================================

class ProficiencyLevel(models.Model):

    name = models.CharField(max_length=50, unique=True)

    minimum_score = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    maximum_score = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
