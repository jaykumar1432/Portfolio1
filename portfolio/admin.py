from django.contrib import admin

from .models import (
    ContactMessage,
    Project,
    SiteProfile,
    Skill,
    Specialization,
    UserProfile,
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone_number", "email", "subject", "created_at")
    search_fields = ("name", "phone_number", "email", "subject", "message")
    list_filter = ("created_at",)
    ordering = ("-created_at",)


admin.site.register(SiteProfile)
admin.site.register(Specialization)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(UserProfile)
