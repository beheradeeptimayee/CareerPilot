from django.contrib import admin

# Register your models here.
from roadmaps.models import LearningRoadmap,RoadmapSkill,LearningContent,LearningModule,UserModuleProgress

@admin.register(LearningRoadmap)
class LearningRoadmapAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "user",
        "career",
        "status",
        "overall_progress",
    )
    list_filter = ("status", "career")
    search_fields = (
        "title",
        "user__username",
        "career__name",
    )


@admin.register(RoadmapSkill)
class RoadmapSkillAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "roadmap",
        "skill",
        "priority",
        "current_score",
        "target_score",
        "status",
    )
    list_filter = ("priority", "status", "skill")
    search_fields = (
        "skill__name",
        "roadmap__title",
        "roadmap__user__username",
    )


@admin.register(LearningContent)
class LearningContentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "skill",
        "difficulty",
        "source",
        "is_active",
        "updated_at",
    )
    list_filter = (
        "skill",
        "difficulty",
        "source",
        "is_active",
    )
    search_fields = (
        "title",
        "description",
        "skill__name",
    )
    ordering = ("skill__name", "order")
    readonly_fields = ("created_at", "updated_at")


@admin.register(LearningModule)
class LearningModuleAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "roadmap_skill",
        "content_source",
        "order",
        "difficulty",
        "is_active",
    )
    list_filter = (
        "difficulty",
        "is_active",
    )
    search_fields = (
        "title",
        "description",
        "roadmap_skill__skill__name",
    )
    ordering = ("roadmap_skill", "order")


@admin.register(UserModuleProgress)
class UserModuleProgressAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "module",
        "status",
        "progress",
        "updated_at",
    )
    list_filter = ("status",)
    search_fields = (
        "user__username",
        "module__title",
    )