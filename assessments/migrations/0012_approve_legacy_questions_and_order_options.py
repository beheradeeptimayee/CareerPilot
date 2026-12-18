
from django.db import migrations


def preserve_existing_questions(apps, schema_editor):
    Question = apps.get_model("assessments", "Question")
    QuestionOption = apps.get_model("assessments", "QuestionOption")

    # Preserve all existing questions as approved.
    Question.objects.all().update(
        review_status="APPROVED",
        is_active=True
    )

    # Give existing options sequential ordering.
    for question in Question.objects.all():
        options = QuestionOption.objects.filter(
            question_id=question.id
        ).order_by("id")

        for index, option in enumerate(options, start=1):
            option.order = index
            option.save(update_fields=["order"])


class Migration(migrations.Migration):

    dependencies = [
        ("assessments", "0011_assessmentattemptquestion_questiongenerationbatch_and_more"),
    ]

    operations = [
        migrations.RunPython(
            preserve_existing_questions,
            migrations.RunPython.noop
        ),
    ]
