from django.urls import path
from roadmaps import views


urlpatterns = [
    path('ai-planner/', views.ai_learning_planner, name='ai_learning_planner'),
    path('ai-planner/generate/', views.generate_learning_plan, name='generate_learning_plan'),
    path('ai-planner/save/', views.save_learning_plan, name='save_learning_plan'),

    path('<slug:career_slug>/', views.roadmap_dashboard, name='roadmap_dashboard'),
    path('<slug:career_slug>/build/', views.build_roadmap, name='build_roadmap'),
    path('<slug:career_slug>/skill/<int:skill_id>/', views.skill_learning, name='skill_learning'),
    path('<slug:career_slug>/skill/<int:skill_id>/module/<int:module_id>/', views.module_learning, name='module_learning'),
]