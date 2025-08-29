from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email is required")

        email = self.normalize_email(email)

        # Default role is student unless specified
        extra_fields.setdefault("role", "student")

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("role", "admin")
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("lecturer", "Lecturer"),
        ("student", "Student"),
    )

    # Remove username and use email instead
    username = None
    email = models.EmailField(unique=True)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []  # no extra fields required

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.role})"

    # Convenience helpers
    @property
    def is_student(self):
        return self.role == "student"

    @property
    def is_lecturer(self):
        return self.role == "lecturer"

    @property
    def is_admin(self):
        return self.role == "admin"


class StudentProfile(models.Model):
    LEVEL_CHOICES = (
        ("100", "100 Level"),
        ("200", "200 Level"),
        ("300", "300 Level"),
        ("400", "400 Level"),
    )
    DEPARTMENT_CHOICES = (
        ("comp sci", "Computer Science"),
        ("math", "Mathematics"),
        ("phy", "Physics"),
    )

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="student_profile")
    reg_no = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)

    def __str__(self):
        # Best readable format for admin
        return f"{self.user.first_name} {self.user.last_name} - {self.reg_no} ({self.get_department_display()})"


class Lecturer(models.Model):
    DEPARTMENT_CHOICES = (
        ("comp sci", "Computer Science"),
        ("math", "Mathematics"),
        ("phy", "Physics"),
    )

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="lecturer_profile")
    phone = models.CharField(max_length=20, blank=True, null=True)
    profile_pic = models.ImageField(upload_to="lecturer_pics/", blank=True, null=True)
    department = models.CharField(max_length=100, choices=DEPARTMENT_CHOICES)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.department})"


class Document(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="documents/")
    sender = models.ForeignKey(Lecturer, on_delete=models.CASCADE, related_name="sent_documents")
    department = models.CharField(max_length=100, choices=StudentProfile.DEPARTMENT_CHOICES)
    level = models.CharField(max_length=10, choices=StudentProfile.LEVEL_CHOICES)
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} to {self.department} {self.level}"
