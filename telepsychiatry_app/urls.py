from django.contrib import admin
from django.urls import path, include
from apps.core import views as core_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", core_views.home, name="home"),
    path("accounts/", include("apps.accounts.urls")),
    path("appointments/", include("appointments.urls")),
    path("chat/", include("chat.urls")),
    path("assessments/", include("assessments.urls")),
    path("dashboard/", include("dashboard.urls")),
]
