from pathlib import Path

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import redirect, render

from .forms import ContactForm, LoginForm, SignUpForm
from .models import Project, SiteProfile, Skill, Specialization


def _default_profile():
    return {
        "full_name": "Jay Kumar Mahato",
        "brand_name": "JayDev",
        "role": "Python Developer",
        "hero_description": "Python Developer focused on automation, backend systems, and real-world problem solving.",
        "about_text": "I am a junior Python developer focused on building automation scripts, backend systems, and API-based solutions. I enjoy solving real-world problems using clean and efficient code.",
        "email": "jay@example.com",
        "github_url": "https://github.com/jaykumar1432",
        "cv_url": "",
    }


def _default_specializations():
    return [
        {"title": "Python Developer (Automation & Backend)"},
        {"title": "Cybersecurity Enthusiast (Learning Phase)"},
    ]


def _default_skills():
    return [
        {"title": "Python", "description": "Automation, APIs, Scripting"},
        {"title": "Git & Linux", "description": "Version control and system usage"},
        {"title": "Cybersecurity Tools", "description": "Learning phase"},
    ]


def _default_projects():
    return [
        {
            "category": "python",
            "title": "File Automation Tool",
            "problem": "Manual file sorting",
            "solution": "Python automation script",
            "tech_stack": "Python",
            "result": "Reduced manual work by 70%",
            "github_url": "https://github.com/jaykumar1432",
            "category_label": "Python",
        },
        {
            "category": "web",
            "title": "API Backend System",
            "problem": "Data handling inefficiency",
            "solution": "REST API using Python",
            "tech_stack": "Python, Flask",
            "result": "Faster data processing",
            "github_url": "https://github.com/jaykumar1432",
            "category_label": "Web",
        },
        {
            "category": "security",
            "title": "Log Monitoring Script",
            "problem": "Security log tracking",
            "solution": "Python log analyzer",
            "tech_stack": "Python",
            "result": "Early issue detection",
            "github_url": "https://github.com/jaykumar1432",
            "category_label": "Security",
        },
    ]


def _portfolio_context():
    profile = SiteProfile.objects.first()
    specializations = list(Specialization.objects.all())
    skills = list(Skill.objects.all())
    projects = list(Project.objects.all())

    if not profile:
        profile = _default_profile()
    if not specializations:
        specializations = _default_specializations()
    if not skills:
        skills = _default_skills()
    if not projects:
        projects = _default_projects()

    categories = [
        ("all", "All"),
        ("python", "Python"),
        ("web", "Web"),
        ("security", "Security"),
    ]

    return {
        "profile": profile,
        "specializations": specializations,
        "skills": skills,
        "projects": projects,
        "categories": categories,
    }


def home(request):
    return render(request, "portfolio/home.html", _portfolio_context())


def about(request):
    return render(request, "portfolio/about.html", _portfolio_context())


def skills_page(request):
    return render(request, "portfolio/skills.html", _portfolio_context())


def projects_page(request):
    return render(request, "portfolio/projects.html", _portfolio_context())


def contact(request):
    context = _portfolio_context()
    if request.method == "POST":
        contact_form = ContactForm(request.POST)
        if contact_form.is_valid():
            contact_form.save()
            messages.success(request, "Your message has been sent successfully.")
            return redirect("contact")
        messages.error(request, "Please fill in the required contact fields correctly.")
    else:
        contact_form = ContactForm()

    context["contact_form"] = contact_form
    return render(request, "portfolio/contact.html", context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        messages.success(request, "You are now logged in.")
        return redirect("home")
    if request.method == "POST" and form.errors:
        messages.error(request, "Please enter valid login details.")
    return render(request, "registration/login.html", {"form": form})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created successfully.")
        return redirect("home")
    if request.method == "POST" and form.errors:
        messages.error(request, "Please complete the required signup fields correctly.")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def download_resume(request):
    resume_path = (
        Path(__file__).resolve().parent.parent
        / "templates"
        / "portfolio"
        / "Mid_CVJ2.pdf"
    )
    if not resume_path.exists():
        raise Http404("Resume file not found.")
    return FileResponse(
        resume_path.open("rb"),
        as_attachment=True,
        filename="Jay_Kumar_Mahato_Resume.pdf",
        content_type="application/pdf",
    )


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("home")
