from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group
from django.contrib.sites.models import Site
from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount, SocialApp, SocialToken

from .models import *


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("email", "role", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")
    ordering = ("email",)
    search_fields = ("email",)

    # remove username, use email instead
    fieldsets = (
        (None, {"fields": ("email", "password", "role")}),
        ("Permissions", {
            "fields": ("is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "password1", "password2", "role", "is_staff", "is_active")},
        ),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("reg_no", "department", "level", "user")
    list_filter = ("department", "level")
    search_fields = ("reg_no", "user__email")


# register the custom user
admin.site.register(CustomUser, CustomUserAdmin)

# 🔹 Remove all the models you don’t use
for model in [Group, Site, EmailAddress, SocialAccount, SocialApp, SocialToken]:
    try:
        admin.site.unregister(model)
    except admin.sites.NotRegistered:
        pass


@admin.register(Lecturer)
class LecturerAdmin(admin.ModelAdmin):
    list_display = ("user", "department", "phone")
    list_filter = ("department",)
    search_fields = ("user__email", "user__first_name", "user__last_name", "phone")


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "sender", "department", "level", "sent_at")
    list_filter = ("department", "level", "sent_at")
    search_fields = ("title", "sender__user__email", "department", "level")
    readonly_fields = ("sent_at",)