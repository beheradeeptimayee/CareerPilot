from decimal import Decimal
import random
# Create your views.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from roadmaps.models import LearningModule, UserModuleProgress
from quizzes.models import (
    Quiz,
    QuizAttempt,
    QuizAnswer,
    QuizAttemptQuestion,
)


@login_required
@require_POST
def quiz_start(request, quiz_id):
    quiz = get_object_or_404(
        Quiz.objects.select_related(
            "module",
            "module__roadmap_skill",
            "module__roadmap_skill__roadmap",
            "module__roadmap_skill__roadmap__career",
        ),
        id=quiz_id,
        is_active=True,
        module__roadmap_skill__roadmap__user=request.user,
    )

    questions = list(
        quiz.questions.prefetch_related("options").all()
    )

    # Every question must have at least one correct option.
    if not questions or any(
        not any(option.is_correct for option in question.options.all())
        for question in questions
    ):
        messages.error(request, "This quiz is not ready yet.")
        return redirect(
            "module_learning",
            career_slug=quiz.module.roadmap_skill.roadmap.career.slug,
            skill_id=quiz.module.roadmap_skill.skill_id,
            module_id=quiz.module_id,
        )

    random.shuffle(questions)

    # Create the attempt and its question order together.
    with transaction.atomic():
        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            status="IN_PROGRESS",
        )

        QuizAttemptQuestion.objects.bulk_create([
            QuizAttemptQuestion(
                attempt=attempt,
                question=question,
                order=position,
            )
            for position, question in enumerate(questions, start=1)
        ])

    return redirect("quiz_question", attempt_id=attempt.id)


@login_required
def quiz_question(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt.objects.select_related(
            "quiz",
            "quiz__module",
            "quiz__module__roadmap_skill",
            "quiz__module__roadmap_skill__roadmap",
        ),
        id=attempt_id,
        user=request.user,
        status="IN_PROGRESS",
        quiz__module__roadmap_skill__roadmap__user=request.user,
    )

    answered_ids = attempt.answers.values_list(
        "question_id",
        flat=True,
    )

    # Follow the saved randomized order for this attempt.
    attempt_question = (
        attempt.attempt_questions
        .exclude(question_id__in=answered_ids)
        .select_related("question")
        .prefetch_related("question__options")
        .first()
    )

    if attempt_question is None:
        return redirect("quiz_complete", attempt_id=attempt.id)

    question = attempt_question.question

    if request.method == "POST":
        selected_option_id = request.POST.get("selected_option")

        selected_option = get_object_or_404(
            question.options,
            id=selected_option_id,
        )

        QuizAnswer.objects.create(
            attempt=attempt,
            question=question,
            selected_option=selected_option,
            is_correct=selected_option.is_correct,
            marks_awarded=(
                question.marks if selected_option.is_correct else 0
            ),
        )

        return redirect("quiz_question", attempt_id=attempt.id)

    return render(
        request,
        "quizzes/quiz_question.html",
        {
            "attempt": attempt,
            "question": question,
            "attempt_question": attempt_question,
            "total_questions": attempt.attempt_questions.count(),
            "answered_count": attempt.answers.count(),
        },
    )


@login_required
def quiz_complete(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt.objects.select_related(
            "quiz",
            "quiz__module",
            "quiz__module__roadmap_skill",
            "quiz__module__roadmap_skill__roadmap",
        ),
        id=attempt_id,
        user=request.user,
        quiz__module__roadmap_skill__roadmap__user=request.user,
    )

    # Handle an already completed attempt.
    if attempt.status == "COMPLETED":
        score = attempt.score
        passed = score >= attempt.quiz.passing_score

        module_progress = UserModuleProgress.objects.filter(
            user=request.user,
            module=attempt.quiz.module,
        ).first()

        assigned_questions = list(
            attempt.attempt_questions
            .select_related("question")
            .order_by("order")
        )

        answer_map = {
            answer.question_id: answer
            for answer in attempt.answers.select_related(
                "question", "selected_option"
            )
        }

        review_answers = [
            answer_map[item.question_id]
            for item in assigned_questions
            if item.question_id in answer_map
        ]

        return render(
            request,
            "quizzes/quiz_complete.html",
            {
                "attempt": attempt,
                "score": score,
                "passed": passed,
                "module_progress": module_progress,
                "review_answers": review_answers,
            },
        )

    # Lock the attempt to prevent simultaneous completion.
    with transaction.atomic():
        attempt = QuizAttempt.objects.select_for_update().get(
            id=attempt.id,
            user=request.user,
            quiz__module__roadmap_skill__roadmap__user=request.user,
        )

        if attempt.status == "COMPLETED":
            return redirect("quiz_complete", attempt_id=attempt.id)

        # Get only the questions assigned to this attempt.
        assigned_questions = list(
            attempt.attempt_questions
            .select_related("question")
            .order_by("order")
        )

        # Handle attempts without assigned questions.
        if not assigned_questions:
            messages.error(
                request,
                "This quiz attempt has no assigned questions. Please start again."
            )
            return redirect(
                "module_learning",
                career_slug=attempt.quiz.module.roadmap_skill.roadmap.career.slug,
                skill_id=attempt.quiz.module.roadmap_skill.skill_id,
                module_id=attempt.quiz.module_id,
            )

        assigned_question_ids = [
            item.question_id for item in assigned_questions
        ]

        # Retrieve answers belonging to this attempt's assigned questions.
        answers = list(
            attempt.answers.filter(
                question_id__in=assigned_question_ids
            ).select_related("question", "selected_option")
        )

        answered_question_ids = {
            answer.question_id for answer in answers
        }

        # Do not complete a quiz while questions remain unanswered.
        if len(answered_question_ids) != len(assigned_questions):
            messages.info(
                request,
                "Please answer all quiz questions before completing the quiz."
            )
            return redirect("quiz_question", attempt_id=attempt.id)

        # Calculate total marks using assigned questions only.
        total_marks = sum(
            item.question.marks for item in assigned_questions
        )

        obtained_marks = sum(
            answer.marks_awarded for answer in answers
        )

        score = (
            Decimal(obtained_marks) / Decimal(total_marks) * Decimal("100")
            if total_marks > 0
            else Decimal("0")
        )

        attempt.score = score
        attempt.status = "COMPLETED"
        attempt.completed_at = timezone.now()

        attempt.save(
            update_fields=["score", "status", "completed_at"]
        )

        passed = score >= attempt.quiz.passing_score
        module_progress = None

        # Update module progress only after passing.
        if passed:
            module = attempt.quiz.module

            module_progress, _ = UserModuleProgress.objects.get_or_create(
                user=request.user,
                module=module,
            )

            module_progress.status = "COMPLETED"
            module_progress.progress = 100

            if not module_progress.started_at:
                module_progress.started_at = timezone.now()

            if not module_progress.completed_at:
                module_progress.completed_at = timezone.now()

            module_progress.save()

            # Recalculate skill progress.
            roadmap_skill = module.roadmap_skill

            active_modules = LearningModule.objects.filter(
                roadmap_skill=roadmap_skill,
                is_active=True,
            )

            total_modules = active_modules.count()

            completed_modules = UserModuleProgress.objects.filter(
                user=request.user,
                module__in=active_modules,
                status="COMPLETED",
            ).count()

            skill_progress = (
                Decimal(completed_modules)
                / Decimal(total_modules)
                * Decimal("100")
                if total_modules
                else Decimal("0")
            )

            roadmap_skill.progress = skill_progress

            if skill_progress >= Decimal("100"):
                roadmap_skill.status = "COMPLETED"
            elif skill_progress > Decimal("0"):
                roadmap_skill.status = "IN_PROGRESS"
            else:
                roadmap_skill.status = "NOT_STARTED"

            roadmap_skill.save(
                update_fields=["progress", "status"]
            )

            # Recalculate overall roadmap progress.
            roadmap = roadmap_skill.roadmap

            all_active_modules = LearningModule.objects.filter(
                roadmap_skill__roadmap=roadmap,
                is_active=True,
            )

            total_roadmap_modules = all_active_modules.count()

            completed_roadmap_modules = UserModuleProgress.objects.filter(
                user=request.user,
                module__in=all_active_modules,
                status="COMPLETED",
            ).count()

            roadmap.overall_progress = (
                Decimal(completed_roadmap_modules)
                / Decimal(total_roadmap_modules)
                * Decimal("100")
                if total_roadmap_modules
                else Decimal("0")
            )

            roadmap.save(update_fields=["overall_progress"])

    # Display answers in the same randomized order as the attempt.
    answer_map = {
        answer.question_id: answer
        for answer in attempt.answers.select_related(
            "question", "selected_option"
        )
    }

    review_answers = [
        answer_map[item.question_id]
        for item in assigned_questions
        if item.question_id in answer_map
    ]

    return render(
        request,
        "quizzes/quiz_complete.html",
        {
            "attempt": attempt,
            "score": score,
            "passed": passed,
            "module_progress": module_progress,
            "review_answers": review_answers,
        },
    )
