from django.contrib.auth.models import User
from django.db import models


class SiteProfile(models.Model):
    full_name = models.CharField(max_length=120)
    brand_name = models.CharField(max_length=50, default="JayDev")
    role = models.CharField(max_length=120)
    hero_description = models.TextField()
    about_text = models.TextField()
    email = models.EmailField()
    github_url = models.URLField(blank=True)
    cv_url = models.URLField(blank=True)

    def __str__(self):
        return self.full_name


class Specialization(models.Model):
    title = models.CharField(max_length=120)

    def __str__(self):
        return self.title


class Skill(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()

    def __str__(self):
        return self.title


class Project(models.Model):
    CATEGORY_CHOICES = [
        ("python", "Python"),
        ("web", "Web"),
        ("security", "Security"),
    ]

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=150)
    problem = models.CharField(max_length=255)
    solution = models.CharField(max_length=255)
    tech_stack = models.CharField(max_length=255)
    result = models.CharField(max_length=255)
    github_url = models.URLField(blank=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.email})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.full_name or self.user.username
