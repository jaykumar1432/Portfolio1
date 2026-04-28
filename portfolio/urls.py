from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("skills/", views.skills_page, name="skills"),
    path("projects/", views.projects_page, name="projects"),
    path("contact/", views.contact, name="contact"),
    path("resume/download/", views.download_resume, name="download_resume"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
]
