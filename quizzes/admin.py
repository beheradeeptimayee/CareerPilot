from django.contrib import admin
from quizzes.models import Quiz, QuizQuestion, QuizOption, QuizAttempt, QuizAnswer
# Register your models here.


class QuizOptionInline(admin.TabularInline):
    model = QuizOption
    extra = 4


class QuizQuestionInline(admin.StackedInline):
    model = QuizQuestion
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "module", "passing_score", "is_active", "created_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("title", "description")
    list_editable = ("is_active",)
    inlines = [QuizQuestionInline]


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "quiz", "order", "marks")
    list_filter = ("quiz",)
    search_fields = ("question_text",)
    inlines = [QuizOptionInline]


@admin.register(QuizOption)
class QuizOptionAdmin(admin.ModelAdmin):
    list_display = ("option_text", "question", "is_correct")
    list_filter = ("is_correct",)
    search_fields = ("option_text",)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "quiz", "score", "status", "started_at", "completed_at")
    list_filter = ("status", "quiz")
    search_fields = ("user__username", "quiz__title")
    readonly_fields = ("started_at",)


@admin.register(QuizAnswer)
class QuizAnswerAdmin(admin.ModelAdmin):
    list_display = ("attempt", "question", "selected_option", "is_correct", "marks_awarded")
    list_filter = ("is_correct",)
    search_fields = ("attempt__user__username", "question__question_text")
