from django.shortcuts import render,get_object_or_404, redirect
from django.utils import timezone
# Create your views here.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from assessments.models import AssessmentAttempt, SkillResult
from careers.models import Career, CareerSkill,Skill
from roadmaps.models import LearningRoadmap,LearningContent,LearningModule,RoadmapSkill,UserModuleProgress
from decimal import Decimal
from quizzes.models import QuizAttempt,CodingChallenge,CodingSubmission
from django.db import transaction
import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.urls import reverse

def calculate_priority(gap):
    if gap >= Decimal('40'):
        return 'HIGH'
    elif gap >= Decimal('20'):
        return 'MEDIUM'
    else:
        return 'LOW'

def check_module_completion(user, module, progress):
    """
    Check whether all configured learning stages are completed.
    """

    requirements = {
        "theory": not module.requires_theory,
        "quiz": not module.requires_quiz,
        "coding": not module.requires_coding,
    }

    # 1. Theory completion
    if module.requires_theory:
        requirements["theory"] = bool(
            progress.theory_completed_at
        )

    # 2. Quiz completion
    quiz = getattr(module, "quiz", None)

    if module.requires_quiz and quiz and quiz.is_active:
        requirements["quiz"] = QuizAttempt.objects.filter(
            user=user,
            quiz=quiz,
            status="COMPLETED",
            score__gte=quiz.passing_score,
        ).exists()

    elif module.requires_quiz:
        # No active quiz configured: do not block completion.
        requirements["quiz"] = True

    # 3. Coding completion
    required_challenges = CodingChallenge.objects.filter(
        module=module,
        is_active=True,
        is_required=True,
    )

    if module.requires_coding and required_challenges.exists():
        passed_challenges = (
            CodingSubmission.objects.filter(
                user=user,
                challenge__in=required_challenges,
                status="PASSED",
            )
            .values("challenge_id")
            .distinct()
            .count()
        )

        required_count = min(
            module.minimum_coding_challenges,
            required_challenges.count(),
        )

        requirements["coding"] = (
            passed_challenges >= required_count
        )

    elif module.requires_coding:
        # No active coding challenges configured yet.
        requirements["coding"] = True

    is_complete = all(requirements.values())

    return {
        "is_complete": is_complete,
        "requirements": requirements,
    }

MODULE_TEMPLATES = {
    'Python': [
        ('Python Fundamentals', 'Introduction to Python, syntax, variables, and basic programming concepts.', 30, 'BEGINNER'),
        ('Variables and Data Types', 'Learn Python variables, numbers, strings, lists, tuples, sets, and dictionaries.', 30, 'BEGINNER'),
        ('Control Flow', 'Learn conditions, loops, break, continue, and pass statements.', 35, 'BEGINNER'),
        ('Functions', 'Learn how to create functions, use parameters, return values, and understand scope.', 40, 'BEGINNER'),
        ('Object-Oriented Programming', 'Learn classes, objects, inheritance, encapsulation, and polymorphism.', 50, 'INTERMEDIATE'),
        ('Exception Handling', 'Learn try, except, else, finally, and custom exceptions.', 35, 'INTERMEDIATE'),
    ],

    'Django': [
        ('Django Fundamentals', 'Understand Django architecture, projects, applications, and the MVT pattern.', 35, 'BEGINNER'),
        ('Django Project Structure', 'Learn Django settings, URLs, apps, templates, and static files.', 35, 'BEGINNER'),
        ('Models and ORM', 'Learn Django models, relationships, migrations, and ORM queries.', 50, 'INTERMEDIATE'),
        ('Views and URLs', 'Learn function-based views, URL routing, request handling, and responses.', 40, 'INTERMEDIATE'),
        ('Templates and Forms', 'Learn Django templates, template inheritance, forms, and validation.', 45, 'INTERMEDIATE'),
        ('Django REST Framework', 'Learn serializers, API views, authentication, and REST API development.', 60, 'ADVANCED'),
    ],

    'REST APIs': [
        ('REST API Fundamentals', 'Understand REST architecture, resources, endpoints, and HTTP methods.', 30, 'BEGINNER'),
        ('HTTP Methods and Status Codes', 'Learn GET, POST, PUT, PATCH, DELETE and common HTTP status codes.', 30, 'BEGINNER'),
        ('API Requests and Responses', 'Understand request data, response formats, headers, and JSON.', 35, 'INTERMEDIATE'),
        ('Authentication and Authorization', 'Learn authentication concepts and securing API endpoints.', 45, 'INTERMEDIATE'),
        ('API Validation and Error Handling', 'Learn input validation and consistent API error responses.', 40, 'INTERMEDIATE'),
    ],

    'SQL': [
        ('SQL Fundamentals', 'Learn databases, tables, records, and basic SQL syntax.', 30, 'BEGINNER'),
        ('SELECT and Filtering', 'Learn SELECT, WHERE, ORDER BY, DISTINCT, LIKE, and filtering.', 35, 'BEGINNER'),
        ('Joins', 'Learn INNER JOIN, LEFT JOIN, RIGHT JOIN, and SELF JOIN.', 45, 'INTERMEDIATE'),
        ('Aggregate Functions', 'Learn COUNT, SUM, AVG, MIN, MAX, GROUP BY, and HAVING.', 40, 'INTERMEDIATE'),
        ('Subqueries', 'Learn nested queries, correlated subqueries, and practical use cases.', 45, 'INTERMEDIATE'),
        ('Indexes and Query Optimization', 'Understand indexes and techniques for improving query performance.', 45, 'ADVANCED'),
    ],

    'PostgreSQL': [
        ('PostgreSQL Fundamentals', 'Understand PostgreSQL architecture, databases, schemas, and basic commands.', 30, 'BEGINNER'),
        ('PostgreSQL Data Types', 'Learn PostgreSQL-specific and commonly used data types.', 30, 'BEGINNER'),
        ('Constraints and Relationships', 'Learn primary keys, foreign keys, unique, check, and not-null constraints.', 40, 'INTERMEDIATE'),
        ('Sequences and Identity Columns', 'Understand sequences and identity columns for generated values.', 30, 'INTERMEDIATE'),
        ('Indexes and Views', 'Learn PostgreSQL indexes and database views.', 40, 'INTERMEDIATE'),
        ('Useful PostgreSQL Commands', 'Learn practical psql commands and database management operations.', 30, 'INTERMEDIATE'),
    ],

    'Git': [
        ('Git Fundamentals', 'Understand repositories, commits, branches, and Git workflow.', 30, 'BEGINNER'),
        ('Working with Commits', 'Learn add, commit, status, log, and viewing changes.', 30, 'BEGINNER'),
        ('Branches and Merging', 'Learn branch creation, switching, merging, and resolving conflicts.', 40, 'INTERMEDIATE'),
        ('Remote Repositories', 'Learn push, pull, fetch, and working with remote repositories.', 35, 'INTERMEDIATE'),
        ('Git Workflow', 'Learn practical Git workflows for software development projects.', 40, 'INTERMEDIATE'),
    ],

    'GitHub': [
        ('GitHub Fundamentals', 'Understand repositories, README files, issues, and project structure.', 30, 'BEGINNER'),
        ('Push Projects to GitHub', 'Learn how to connect local projects and push code to GitHub.', 30, 'BEGINNER'),
        ('Branches and Pull Requests', 'Learn GitHub branches, pull requests, and collaboration workflows.', 40, 'INTERMEDIATE'),
        ('GitHub Project Management', 'Learn issues, project organization, and repository management.', 35, 'INTERMEDIATE'),
        ('Professional GitHub Profile', 'Learn how to organize repositories and present projects professionally.', 30, 'INTERMEDIATE'),
    ],
}


def sync_roadmap_learning_content(roadmap):
    """
    Synchronize active shared lessons with existing roadmap skills.

    Existing module IDs and learning progress are preserved.
    Missing lessons are added only once during normal sequential
    roadmap requests.
    """
    with transaction.atomic():
        roadmap_skills = (
            RoadmapSkill.objects
            .filter(roadmap=roadmap)
            .select_related('skill')
        )

        for roadmap_skill in roadmap_skills:
            shared_contents = LearningContent.objects.filter(
                skill=roadmap_skill.skill,
                is_active=True
            ).order_by('order', 'title')

            for content in shared_contents:
                # Reuse a module already linked to this lesson.
                module = LearningModule.objects.filter(
                    roadmap_skill=roadmap_skill,
                    content_source=content
                ).first()

                if module:
                    # Update lesson details without replacing
                    # the module or its progress records.
                    changed_fields = []

                    fields_to_sync = {
                        'title': content.title,
                        'description': content.description,
                        'estimated_minutes': content.estimated_minutes,
                        'difficulty': content.difficulty,
                    }

                    for field, value in fields_to_sync.items():
                        if getattr(module, field) != value:
                            setattr(module, field, value)
                            changed_fields.append(field)

                    if changed_fields:
                        module.save(update_fields=changed_fields)

                    continue

                # If a matching fallback module exists, connect it
                # to the shared lesson instead of creating a duplicate.
                module = LearningModule.objects.filter(
                    roadmap_skill=roadmap_skill,
                    title=content.title,
                    content_source__isnull=True
                ).first()

                if module:
                    module.content_source = content
                    module.title = content.title
                    module.description = content.description
                    module.estimated_minutes = content.estimated_minutes
                    module.difficulty = content.difficulty

                    module.save(update_fields=[
                        'content_source',
                        'title',
                        'description',
                        'estimated_minutes',
                        'difficulty',
                    ])

                    continue

                # Append a new lesson after existing modules.
                last_module = (
                    LearningModule.objects
                    .filter(roadmap_skill=roadmap_skill)
                    .order_by('-order')
                    .first()
                )

                next_order = (
                    last_module.order + 1
                    if last_module else 1
                )

                LearningModule.objects.create(
                    roadmap_skill=roadmap_skill,
                    content_source=content,
                    title=content.title,
                    description=content.description,
                    order=next_order,
                    estimated_minutes=content.estimated_minutes,
                    difficulty=content.difficulty,
                    is_active=True,
                )


@login_required
def build_roadmap(request, career_slug):
    career = get_object_or_404(Career,slug=career_slug,is_active=True )

    # Find the user's latest completed assessment.
    latest_attempt = (
        AssessmentAttempt.objects
        .filter(
            user=request.user,
            assessment__career=career,
            status='COMPLETED'
        )
        .order_by('-completed_at')
        .first()
    )

    if not latest_attempt:
        return redirect(
            'assessment_intro',
            career_slug=career.slug
        )

    # Collect the latest skill results.
    skill_results = {
        result.skill_id: result
        for result in SkillResult.objects.filter(
            attempt=latest_attempt
        ).select_related('skill')
    }

    # Get or create the roadmap without replacing it.
    roadmap, created = LearningRoadmap.objects.get_or_create(
        user=request.user,
        career=career,
        defaults={
            'title': f'{career.name} Learning Roadmap',
            'status': 'ACTIVE',
            'overall_progress': Decimal('0'),
            'estimated_duration_weeks': 8,
        }
    )

    career_skills = (
        CareerSkill.objects
        .filter(career=career)
        .select_related('skill')
    )

    roadmap_skill_data = []

    for career_skill in career_skills:
        result = skill_results.get(career_skill.skill_id)

        current_score = (
            result.score if result
            else Decimal('0')
        )

        target_score = career_skill.target_proficiency

        gap_score = max(
            target_score - current_score,
            Decimal('0')
        )

        if current_score >= target_score:
            priority = 'LOW'
        else:
            priority = calculate_priority(gap_score)

        roadmap_skill_data.append({
            'skill': career_skill.skill,
            'priority': priority,
            'current_score': current_score,
            'target_score': target_score,
            'gap_score': gap_score,
        })

    # Sort skills by priority.
    priority_order = {
        'HIGH': 1,
        'MEDIUM': 2,
        'LOW': 3,
    }

    roadmap_skill_data.sort(
        key=lambda item: priority_order[item['priority']]
    )

    for order, data in enumerate(
        roadmap_skill_data,
        start=1
    ):
        # Reuse an existing roadmap skill if it exists.
        roadmap_skill, created = (
            RoadmapSkill.objects.get_or_create(
                roadmap=roadmap,
                skill=data['skill'],
                defaults={
                    'priority': data['priority'],
                    'current_score': data['current_score'],
                    'target_score': data['target_score'],
                    'gap_score': data['gap_score'],
                    'status': 'NOT_STARTED',
                    'progress': Decimal('0'),
                    'order': order,
                }
            )
        )

        # Update assessment-related fields only.
        # Preserve existing status and progress.
        if not created:
            roadmap_skill.priority = data['priority']
            roadmap_skill.current_score = data['current_score']
            roadmap_skill.target_score = data['target_score']
            roadmap_skill.gap_score = data['gap_score']
            roadmap_skill.order = order

            roadmap_skill.save(update_fields=[
                'priority',
                'current_score',
                'target_score',
                'gap_score',
                'order',
            ])

        # Load active lessons from the shared library.
        shared_contents = list(
            LearningContent.objects.filter(
                skill=data['skill'],
                is_active=True
            ).order_by('order', 'title')
        )

        if shared_contents:
            # Find the next available module order.
            last_module = (
                LearningModule.objects
                .filter(roadmap_skill=roadmap_skill)
                .order_by('-order')
                .first()
            )

            next_order = (
                last_module.order + 1
                if last_module else 1
            )

            for content in shared_contents:
                # Skip lessons already linked to this module.
                existing_module = (
                    LearningModule.objects.filter(
                        roadmap_skill=roadmap_skill,
                        content_source=content
                    ).first()
                )

                if existing_module:
                    continue

                # Reuse an identical fallback module if possible.
                existing_module = (
                    LearningModule.objects.filter(
                        roadmap_skill=roadmap_skill,
                        title=content.title,
                        content_source__isnull=True
                    ).first()
                )

                if existing_module:
                    existing_module.content_source = content
                    existing_module.title = content.title
                    existing_module.description = content.description
                    existing_module.estimated_minutes = (
                        content.estimated_minutes
                    )
                    existing_module.difficulty = content.difficulty

                    existing_module.save(update_fields=[
                        'content_source',
                        'title',
                        'description',
                        'estimated_minutes',
                        'difficulty',
                    ])

                    continue

                # Add only the missing lesson.
                LearningModule.objects.create(
                    roadmap_skill=roadmap_skill,
                    content_source=content,
                    title=content.title,
                    description=content.description,
                    order=next_order,
                    estimated_minutes=content.estimated_minutes,
                    difficulty=content.difficulty,
                    is_active=True,
                )

                next_order += 1

        else:
            # Create fallback modules only if this skill
            # has no modules yet.
            has_modules = LearningModule.objects.filter(
                roadmap_skill=roadmap_skill
            ).exists()

            if not has_modules:
                module_templates = MODULE_TEMPLATES.get(
                    data['skill'].name,
                    []
                )

                for module_order, module_data in enumerate(
                    module_templates,
                    start=1
                ):
                    title, description, minutes, difficulty = (
                        module_data
                    )

                    LearningModule.objects.create(
                        roadmap_skill=roadmap_skill,
                        title=title,
                        description=description,
                        order=module_order,
                        estimated_minutes=minutes,
                        difficulty=difficulty,
                        is_active=True,
                    )

    return redirect('roadmap_dashboard',career_slug=career.slug)



@login_required
def roadmap_dashboard(request, career_slug):
    career = get_object_or_404(
        Career,
        slug=career_slug,
        is_active=True
    )

    roadmap = get_object_or_404(
        LearningRoadmap,
        user=request.user,
        career=career,
        status='ACTIVE'
    )

    # Synchronize shared lessons before calculating progress.
    sync_roadmap_learning_content(roadmap)

    roadmap_skills = list(
        roadmap.roadmap_skills
        .select_related('skill')
        .prefetch_related('learning_modules')
        .order_by('order')
    )

    total_modules = 0
    completed_modules = 0
    total_skill_progress = Decimal('0')
    skills_with_modules = 0
    next_module = None

    for roadmap_skill in roadmap_skills:
        modules = list(
            roadmap_skill.learning_modules.filter(
                is_active=True
            ).order_by('order')
        )

        module_count = len(modules)

        progress_records = {
            item.module_id: item
            for item in UserModuleProgress.objects.filter(
                user=request.user,
                module__in=modules
            )
        }

        completed_count = sum(
            1
            for module in modules
            if (
                module.id in progress_records
                and progress_records[module.id].status == 'COMPLETED'
            )
        )

        skill_progress = (
            Decimal(completed_count) / Decimal(module_count)
            * Decimal('100')
            if module_count
            else Decimal('0')
        )

        roadmap_skill.dashboard_total_modules = module_count
        roadmap_skill.dashboard_completed_modules = completed_count
        roadmap_skill.dashboard_progress = skill_progress

        total_modules += module_count
        completed_modules += completed_count

        if module_count:
            total_skill_progress += skill_progress
            skills_with_modules += 1

        # Select the first unfinished lesson in roadmap order.
        if next_module is None:
            for module in modules:
                progress = progress_records.get(module.id)

                if not progress or progress.status != 'COMPLETED':
                    next_module = {
                        'module': module,
                        'roadmap_skill': roadmap_skill,
                    }
                    break

    overall_progress = (
        Decimal(completed_modules) / Decimal(total_modules)
        * Decimal('100')
        if total_modules
        else Decimal('0')
    )

    roadmap.overall_progress = overall_progress
    roadmap.save(update_fields=['overall_progress'])

    return render(
        request,
        'roadmaps/roadmap_dashboard.html',
        {
            'career': career,
            'roadmap': roadmap,
            'roadmap_skills': roadmap_skills,
            'total_modules': total_modules,
            'completed_modules': completed_modules,
            'remaining_modules': total_modules - completed_modules,
            'overall_progress': overall_progress,
            'next_module': next_module,
        }
    )

@login_required
def skill_learning(request, career_slug, skill_id):
    career = get_object_or_404(Career,slug=career_slug,is_active=True)
    roadmap = get_object_or_404(LearningRoadmap,user=request.user,career=career,status='ACTIVE')
    roadmap_skill = get_object_or_404(roadmap.roadmap_skills.select_related('skill'),skill_id=skill_id)
    modules = (roadmap_skill.learning_modules.filter(is_active=True).order_by('order'))

    return render(
        request,
        'roadmaps/skill_learning.html',
        {
            'career': career,
            'roadmap': roadmap,
            'roadmap_skill': roadmap_skill,
            'modules': modules,
        }
    )



@login_required
def module_learning(request, career_slug, skill_id, module_id):
    career = get_object_or_404(
        Career,
        slug=career_slug,
        is_active=True
    )

    roadmap = get_object_or_404(
        LearningRoadmap,
        user=request.user,
        career=career,
        status='ACTIVE'
    )

    roadmap_skill = get_object_or_404(
        RoadmapSkill.objects.select_related('skill'),
        roadmap=roadmap,
        skill_id=skill_id
    )

    module = get_object_or_404(
        LearningModule,
        id=module_id,
        roadmap_skill=roadmap_skill,
        is_active=True
    )

    progress, created = UserModuleProgress.objects.get_or_create(
        user=request.user,
        module=module
    )

    # Handle manual module completion.
    if request.method == 'POST':

        # Verify all required learning stages before completion.
        completion_check = check_module_completion(
            request.user,
            module,
            progress,
        )

        if not completion_check["is_complete"]:
            messages.error(
                request,
                "Please complete all required learning stages before completing this module."
            )
            return redirect(
                'module_learning',
                career_slug=career.slug,
                skill_id=skill_id,
                module_id=module.id,
            )

        now = timezone.now()

        progress.status = 'COMPLETED'
        progress.progress = 100

        if not progress.started_at:
            progress.started_at = now

        if not progress.completed_at:
            progress.completed_at = now

        progress.save()

        # Recalculate progress for this skill.
        active_modules = roadmap_skill.learning_modules.filter(
            is_active=True
        )

        total_modules = active_modules.count()

        completed_modules = UserModuleProgress.objects.filter(
            user=request.user,
            module__in=active_modules,
            status='COMPLETED'
        ).count()

        if total_modules:
            skill_progress = (
                Decimal(completed_modules)
                / Decimal(total_modules)
            ) * Decimal('100')
        else:
            skill_progress = Decimal('0')

        roadmap_skill.progress = skill_progress

        if skill_progress >= Decimal('100'):
            roadmap_skill.status = 'COMPLETED'
        elif skill_progress > Decimal('0'):
            roadmap_skill.status = 'IN_PROGRESS'
        else:
            roadmap_skill.status = 'NOT_STARTED'

        roadmap_skill.save(
            update_fields=['progress', 'status']
        )

        # Recalculate overall roadmap progress.
        all_active_modules = LearningModule.objects.filter(
            roadmap_skill__roadmap=roadmap,
            is_active=True
        )

        total_roadmap_modules = all_active_modules.count()

        completed_roadmap_modules = UserModuleProgress.objects.filter(
            user=request.user,
            module__in=all_active_modules,
            status='COMPLETED'
        ).count()

        if total_roadmap_modules:
            roadmap.overall_progress = (
                Decimal(completed_roadmap_modules)
                / Decimal(total_roadmap_modules)
            ) * Decimal('100')
        else:
            roadmap.overall_progress = Decimal('0')

        roadmap.save(update_fields=['overall_progress'])

        messages.success(
            request,
            f'"{module.title}" marked as complete!'
        )

        # Find the next unfinished active lesson.
        roadmap_modules = LearningModule.objects.filter(
            roadmap_skill__roadmap=roadmap,
            roadmap_skill__status__in=[
                'NOT_STARTED',
                'IN_PROGRESS',
                'COMPLETED',
            ],
            is_active=True,
        ).select_related(
            'roadmap_skill'
        ).order_by(
            'roadmap_skill__order',
            'order',
        )

        next_module = None

        for item in roadmap_modules:
            item_progress = UserModuleProgress.objects.filter(
                user=request.user,
                module=item,
                status='COMPLETED',
            ).exists()

            if not item_progress:
                next_module = item
                break

        if next_module:
            return redirect(
                'module_learning',
                career_slug=career.slug,
                skill_id=next_module.roadmap_skill.skill_id,
                module_id=next_module.id,
            )

        # All lessons are complete.
        return redirect(
            'module_learning',
            career_slug=career.slug,
            skill_id=skill_id,
            module_id=module.id,
        )

    # Get all active lessons in roadmap order.
    roadmap_modules = list(
        LearningModule.objects.filter(
            roadmap_skill__roadmap=roadmap,
            is_active=True,
        )
        .select_related('roadmap_skill', 'roadmap_skill__skill')
        .order_by('roadmap_skill__order', 'order')
    )

    current_index = next(
        (
            index
            for index, item in enumerate(roadmap_modules)
            if item.id == module.id
        ),
        -1,
    )

    previous_module = (
        roadmap_modules[current_index - 1]
        if current_index > 0
        else None
    )

    next_lesson_module = (
        roadmap_modules[current_index + 1]
        if current_index >= 0
        and current_index + 1 < len(roadmap_modules)
        else None
    )

    # Get the user's latest quiz attempt for this module.
    quiz_attempt = None

    if hasattr(module, 'quiz'):
        quiz_attempt = (
            QuizAttempt.objects
            .filter(
                user=request.user,
                quiz=module.quiz,
            )
            .order_by('-completed_at', '-started_at')
            .first()
        )

    return render(
        request,
        'roadmaps/module_learning.html',
        {
            'career': career,
            'roadmap': roadmap,
            'roadmap_skill': roadmap_skill,
            'module': module,
            'progress': progress,
            'previous_module': previous_module,
            'next_lesson_module': next_lesson_module,
            'quiz_attempt': quiz_attempt,
        }
    )



@login_required
@ensure_csrf_cookie
def ai_learning_planner(request):

    careers = Career.objects.filter(
        is_active=True
    ).order_by("name")

    skills = Skill.objects.filter(
        is_active=True
    ).order_by("name")

    default_career = (
        careers.filter(slug="full-stack-developer").first()
        or careers.first()
    )

    default_skill = (
        skills.filter(name__iexact="React").first()
        or skills.first()
    )

    return render(
        request,
        "roadmaps/ai_learning_planner.html",
        {
            "careers": careers,
            "skills": skills,
            "default_career": default_career,
            "default_skill": default_skill,
        }
    )

@login_required
@require_POST
def generate_learning_plan(request):

    try:
        data = json.loads(request.body)

        career_slug = data.get("career")
        skill_id = int(data.get("skill_id"))

        current_level = data.get("current_level")
        target_level = data.get("target_level")

        duration = int(data.get("duration"))
        study_hours = int(data.get("study_hours"))

        preference = data.get("preference", "balanced")
        goal = data.get("goal", "").strip()

    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse(
            {"error": "Invalid planner information."},
            status=400
        )

    valid_levels = ["BEGINNER", "INTERMEDIATE", "ADVANCED"]
    target_levels = ["INTERMEDIATE", "ADVANCED", "JOB_READY"]

    if current_level not in valid_levels or target_level not in target_levels:
        return JsonResponse(
            {"error": "Invalid proficiency level."},
            status=400
        )

    if duration not in [2, 4, 6, 8] or study_hours not in [1, 2, 3, 4]:
        return JsonResponse(
            {"error": "Invalid study duration or hours."},
            status=400
        )

    if preference not in ["balanced", "projects", "practice", "concepts"]:
        return JsonResponse(
            {"error": "Invalid learning preference."},
            status=400
        )

    if len(goal) > 500:
        return JsonResponse(
            {"error": "Your goal must be within 500 characters."},
            status=400
        )

    career = get_object_or_404(
        Career,
        slug=career_slug,
        is_active=True
    )

    career_skill = get_object_or_404(
        CareerSkill.objects.select_related("skill"),
        career=career,
        skill_id=skill_id,
        skill__is_active=True
    )

    skill = career_skill.skill

    # Use the latest completed assessment score when available.
    latest_result = (
        SkillResult.objects.filter(
            attempt__user=request.user,
            attempt__assessment__career=career,
            attempt__status="COMPLETED",
            skill=skill,
        )
        .order_by("-attempt__completed_at")
        .first()
    )

    level_scores = {
        "BEGINNER": Decimal("20"),
        "INTERMEDIATE": Decimal("50"),
        "ADVANCED": Decimal("75"),
    }

    target_scores = {
        "INTERMEDIATE": Decimal("70"),
        "ADVANCED": Decimal("85"),
        "JOB_READY": Decimal("95"),
    }

    current_score = (
        latest_result.score
        if latest_result
        else level_scores[current_level]
    )

    target_score = max(
        career_skill.target_proficiency,
        target_scores[target_level]
    )

    gap_score = max(
        target_score - current_score,
        Decimal("0")
    )

    # First preference: reusable database learning content.
    contents = LearningContent.objects.filter(
        skill=skill,
        is_active=True
    ).order_by("order", "title")

    modules = []

    if contents.exists():

        for content in contents:

            modules.append({
                "content_id": content.id,
                "title": content.title,
                "description": content.description,
                "minutes": content.estimated_minutes,
                "level": content.difficulty.title(),
            })

    else:

        # Second preference: existing module templates.
        templates = MODULE_TEMPLATES.get(skill.name, [])

        for title, description, minutes, difficulty in templates:

            modules.append({
                "content_id": None,
                "title": title,
                "description": description,
                "minutes": minutes,
                "level": difficulty.title(),
            })

    # Final fallback for skills without prepared content.
    if not modules:

        modules = [
            {
                "content_id": None,
                "title": f"{skill.name} Fundamentals",
                "description": f"Understand the basic concepts of {skill.name}.",
                "minutes": 45,
                "level": "Beginner",
            },
            {
                "content_id": None,
                "title": f"{skill.name} Core Concepts",
                "description": f"Learn the important concepts and techniques of {skill.name}.",
                "minutes": 60,
                "level": "Beginner",
            },
            {
                "content_id": None,
                "title": f"{skill.name} Practical Exercises",
                "description": f"Practise using {skill.name} through exercises.",
                "minutes": 75,
                "level": "Intermediate",
            },
            {
                "content_id": None,
                "title": f"Build a {skill.name} Project",
                "description": f"Apply your knowledge in a practical {skill.name} project.",
                "minutes": 120,
                "level": "Intermediate",
            },
        ]

    # Save the draft in the user's session.
    request.session["careerpilot_plan_draft"] = {
        "career_id": career.id,
        "career_slug": career.slug,
        "skill_id": skill.id,
        "current_score": str(current_score),
        "target_score": str(target_score),
        "gap_score": str(gap_score),
        "priority": calculate_priority(gap_score),
        "duration": duration,
        "study_hours": study_hours,
        "current_level": current_level,
        "target_level": target_level,
        "preference": preference,
        "goal": goal,
        "modules": modules,
    }

    return JsonResponse({
        "success": True,
        "career": career.name,
        "skill": skill.name,
        "modules": modules,
        "duration": duration,
        "study_hours": study_hours,
        "current_score": float(current_score),
        "target_score": float(target_score),
        "gap_score": float(gap_score),
        "priority": calculate_priority(gap_score),
    })

@login_required
@require_POST
def save_learning_plan(request):

    draft = request.session.get("careerpilot_plan_draft")

    if not draft:
        return JsonResponse(
            {"error": "Please generate a learning plan first."},
            status=400
        )

    try:
        data = json.loads(request.body)
        edited_titles = data.get("titles")

        if not isinstance(edited_titles, list):
            raise ValueError

        original_modules = draft["modules"]

        if len(edited_titles) != len(original_modules):
            raise ValueError

        for title in edited_titles:
            if (
                not isinstance(title, str)
                or not title.strip()
                or len(title.strip()) > 200
            ):
                raise ValueError

    except (ValueError, TypeError, KeyError, json.JSONDecodeError):
        return JsonResponse(
            {"error": "Invalid learning plan. Please generate it again."},
            status=400
        )

    career = get_object_or_404(
        Career,
        id=draft["career_id"],
        slug=draft["career_slug"],
        is_active=True
    )

    skill = get_object_or_404(
        CareerSkill.objects.select_related("skill"),
        career=career,
        skill_id=draft["skill_id"],
        skill__is_active=True
    ).skill

    with transaction.atomic():

        roadmap, created = LearningRoadmap.objects.get_or_create(
            user=request.user,
            career=career,
            defaults={
                "title": f"{career.name} Learning Roadmap",
                "status": "ACTIVE",
                "estimated_duration_weeks": draft["duration"],
            }
        )

        # Reactivate an existing archived roadmap if necessary.
        roadmap.status = "ACTIVE"
        roadmap.estimated_duration_weeks = draft["duration"]
        roadmap.save(update_fields=[
            "status",
            "estimated_duration_weeks",
            "updated_at",
        ])

        roadmap_skill, created = RoadmapSkill.objects.get_or_create(
            roadmap=roadmap,
            skill=skill,
            defaults={
                "priority": draft["priority"],
                "current_score": draft["current_score"],
                "target_score": draft["target_score"],
                "gap_score": draft["gap_score"],
                "status": "NOT_STARTED",
                "progress": Decimal("0"),
                "order": 1,
            }
        )

        if not created:
            roadmap_skill.priority = draft["priority"]
            roadmap_skill.current_score = draft["current_score"]
            roadmap_skill.target_score = draft["target_score"]
            roadmap_skill.gap_score = draft["gap_score"]

            roadmap_skill.save(update_fields=[
                "priority",
                "current_score",
                "target_score",
                "gap_score",
            ])

        last_module = (
            LearningModule.objects.filter(
                roadmap_skill=roadmap_skill
            )
            .order_by("-order")
            .first()
        )

        next_order = last_module.order + 1 if last_module else 1

        for module_data, edited_title in zip(
            draft["modules"],
            edited_titles
        ):

            title = edited_title.strip()

            content = None

            if (
                module_data["content_id"]
                and title == module_data["title"]
            ):
                content = LearningContent.objects.filter(
                    id=module_data["content_id"],
                    skill=skill,
                    is_active=True,
                ).first()

            # Do not create duplicate modules.
            existing = LearningModule.objects.filter(
                roadmap_skill=roadmap_skill,
                title=title,
            ).first()

            if existing:
                continue

            LearningModule.objects.create(
                roadmap_skill=roadmap_skill,
                content_source=content,
                title=title,
                description=module_data["description"],
                order=next_order,
                estimated_minutes=module_data["minutes"],
                difficulty=module_data["level"].upper(),
                is_active=True,
            )

            next_order += 1

    request.session.pop("careerpilot_plan_draft", None)

    return JsonResponse({
        "success": True,
        "message": "Your learning roadmap has been saved!",
        "redirect_url": reverse(
            "roadmap_dashboard",
            kwargs={"career_slug": career.slug}
        ),
    })