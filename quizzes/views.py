from decimal import Decimal
import random
# Create your views here.
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from roadmaps.models import LearningModule, UserModuleProgress
from quizzes.models import Quiz, QuizAttempt, QuizAnswer,QuizAttemptQuestion


@login_required
def quiz_start(request, quiz_id):
    quiz = get_object_or_404(
        Quiz.objects.select_related("module"),
        id=quiz_id,
        is_active=True,
    )

    if not quiz.questions.filter(options__is_correct=True).exists():
        messages.error(request, "This quiz is not ready yet.")
        return redirect(
            "module_learning",
            career_slug=quiz.module.roadmap_skill.roadmap.career.slug,
            skill_id=quiz.module.roadmap_skill.skill_id,
            module_id=quiz.module_id,
        )

    # Create a shuffled question sequence for this attempt.
    questions = list(quiz.questions.all())
    random.shuffle(questions)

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
        QuizAttempt.objects.select_related("quiz", "quiz__module"),
        id=attempt_id,
        user=request.user,
        status="IN_PROGRESS",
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
        QuizAttempt.objects.select_related("quiz", "quiz__module"),
        id=attempt_id,
        user=request.user,
    )

    # A completed attempt must not be scored or processed again.
    if attempt.status == "COMPLETED":
        score = attempt.score
        passed = score >= attempt.quiz.passing_score

        module_progress = UserModuleProgress.objects.filter(
            user=request.user,
            module=attempt.quiz.module,
        ).first()

        review_answers = (
            attempt.answers
            .select_related("question", "selected_option")
            .order_by("question__order")
        )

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

    with transaction.atomic():
        attempt = QuizAttempt.objects.select_for_update().get(
            id=attempt.id,
            user=request.user,
        )

        if attempt.status == "COMPLETED":
            return redirect("quiz_complete", attempt_id=attempt.id)

        questions = attempt.quiz.questions.all()
        total_marks = sum(question.marks for question in questions)

        answers = attempt.answers.select_related("question")
        obtained_marks = sum(answer.marks_awarded for answer in answers)

        score = (
            Decimal(obtained_marks) / Decimal(total_marks) * Decimal("100")
            if total_marks > 0
            else Decimal("0")
        )

        # Unanswered questions count as zero.
        attempt.score = score
        attempt.status = "COMPLETED"
        attempt.completed_at = timezone.now()
        attempt.save(
            update_fields=["score", "status", "completed_at"]
        )

        passed = score >= attempt.quiz.passing_score
        module_progress = None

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
                Decimal(completed_modules) / Decimal(total_modules) * Decimal("100")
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

            roadmap_skill.save(update_fields=["progress", "status"])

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
                / Decimal(total_roadmap_modules) * Decimal("100")
                if total_roadmap_modules
                else Decimal("0")
            )

            roadmap.save(update_fields=["overall_progress"])

    # This runs whether the student passed or failed.
    review_answers = (
        attempt.answers
        .select_related("question", "selected_option")
        .order_by("question__order")
    )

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
