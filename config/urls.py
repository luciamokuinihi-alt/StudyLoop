
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/accounts/", include("accounts.urls")),
    path("api/curriculum/", include("curriculum.urls")),
    path("api/practice/", include("practice.urls")),
    path("api/progress/", include("progress.urls")),
]"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel
    path("admin/", admin.site.urls),

    # Student accounts: registration, login, profile
    path("api/accounts/", include("accounts.urls")),

    # Curriculum: subjects, topics, notes, search
    path("api/curriculum/", include("curriculum.urls")),

    # AI assistant: explanations, summaries, questions
    path("api/ai/", include("ai.urls")),

    # Practice questions and attempts
    path("api/practice/", include("practice.urls")),

    # Student progress and history
    path("api/progress/", include("progress.urls")),
]


