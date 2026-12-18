from django.db import models
from django.contrib.auth.models import User
# Create your models.

from careers.models import Career, Skill

class LearningRoadmap(models.Model):

    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("COMPLETED", "Completed"),
        ("ARCHIVED", "Archived"),
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="learning_roadmaps",)
    career = models.ForeignKey(Career,on_delete=models.CASCADE,related_name="learning_roadmaps",)
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="ACTIVE",)
    overall_progress = models.DecimalField(max_digits=5,decimal_places=2,default=0.00,)
    estimated_duration_weeks = models.PositiveIntegerField(default=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "career"],
                name="unique_user_career_roadmap",
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.career.name}"


class RoadmapSkill(models.Model):

    PRIORITY_CHOICES = [
        ("HIGH", "High"),
        ("MEDIUM", "Medium"),
        ("LOW", "Low"),
    ]

    STATUS_CHOICES = [
        ("NOT_STARTED", "Not Started"),
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
    ]

    roadmap = models.ForeignKey(LearningRoadmap,on_delete=models.CASCADE,related_name="roadmap_skills",)

    skill = models.ForeignKey(Skill,on_delete=models.CASCADE,related_name="roadmap_skills",)

    priority = models.CharField(max_length=10,choices=PRIORITY_CHOICES,default="MEDIUM",)

    current_score = models.DecimalField(max_digits=5,decimal_places=2,default=0.00,)

    target_score = models.DecimalField(max_digits=5,decimal_places=2,default=70.00,)

    gap_score = models.DecimalField(max_digits=5,decimal_places=2,default=0.00,)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,default="NOT_STARTED",)

    progress = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
    )

    order = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["roadmap", "skill"],
                name="unique_roadmap_skill",
            )
        ]
        ordering = ["order"]

    def __str__(self):
        return f"{self.roadmap} - {self.skill.name}"


class LearningContent(models.Model):
    """
    Reusable learning material for a skill.
    It can be used in multiple students' roadmaps.
    """

    DIFFICULTY_CHOICES = [
        ("BEGINNER", "Beginner"),
        ("INTERMEDIATE", "Intermediate"),
        ("ADVANCED", "Advanced"),
    ]

    SOURCE_CHOICES = [
        ("AI", "AI Generated"),
        ("ADMIN", "Admin Created"),
        ("IMPORTED", "Imported"),
    ]

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name="learning_contents",
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    # Structured fields that AI can populate.
    learning_objectives = models.JSONField(default=list, blank=True)
    topics = models.JSONField(default=list, blank=True)

    # Detailed theory lessons and worked examples.
    theory_sections = models.JSONField(default=list, blank=True)
    examples = models.JSONField(default=list, blank=True)

    practice_tasks = models.JSONField(default=list, blank=True)
    resources = models.JSONField(default=list, blank=True)
    project_idea = models.TextField(blank=True)

    order = models.PositiveIntegerField(default=1)
    estimated_minutes = models.PositiveIntegerField(default=30)

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="BEGINNER",
    )

    source = models.CharField(
        max_length=10,
        choices=SOURCE_CHOICES,
        default="AI",
    )

    generated_by_model = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["skill", "title"],
                name="unique_learning_content_title_per_skill",
            )
        ]
        ordering = ["skill__name", "order", "title"]

    def __str__(self):
        return f"{self.skill.name} - {self.title}"


class LearningModule(models.Model):
    """
    A module assigned to a particular roadmap skill.
    Its content can optionally refer to the shared library.
    """

    DIFFICULTY_CHOICES = [
        ("BEGINNER", "Beginner"),
        ("INTERMEDIATE", "Intermediate"),
        ("ADVANCED", "Advanced"),
    ]

    roadmap_skill = models.ForeignKey(
        RoadmapSkill,
        on_delete=models.CASCADE,
        related_name="learning_modules",
    )

    # New optional reference. Existing modules remain valid.
    content_source = models.ForeignKey(
        LearningContent,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="roadmap_assignments",
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    order = models.PositiveIntegerField(default=1)
    estimated_minutes = models.PositiveIntegerField(default=30)

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="BEGINNER",
    )

    is_active = models.BooleanField(default=True)
     # Learning completion requirements
    requires_theory = models.BooleanField(default=True)
    requires_quiz = models.BooleanField(default=True)
    requires_coding = models.BooleanField(default=True)

    minimum_coding_challenges = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["roadmap_skill", "order"],
                name="unique_module_order_per_skill",
            ),
            models.UniqueConstraint(
                fields=["roadmap_skill", "content_source"],
                condition=models.Q(content_source__isnull=False),
                name="unique_shared_content_per_skill",
            ),
        ]
        ordering = ["order"]
    def __str__(self):
        return f"ID {self.id} - {self.title} - {self.roadmap_skill}"
    
class UserModuleProgress(models.Model):
    STATUS_CHOICES = [
        ("NOT_STARTED", "Not Started"),
        ("IN_PROGRESS", "In Progress"),
        ("COMPLETED", "Completed"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="module_progress",
    )

    module = models.ForeignKey(
        LearningModule,
        on_delete=models.CASCADE,
        related_name="user_progress",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="NOT_STARTED",
    )

    progress = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
    )

    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    theory_completed_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "module"],
                name="unique_user_module_progress",
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.module.title}"
