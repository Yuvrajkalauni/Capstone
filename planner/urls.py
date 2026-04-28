from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.signup, name="signup"),      
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add-session/", views.add_session, name="add_session"),
    path("signup/", views.signup, name="signup"),
    path("add-subject/", views.add_subject, name="add_subject"),
    path("analytics/", views.analytics, name="analytics"),
]
