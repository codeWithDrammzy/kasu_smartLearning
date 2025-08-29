from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
from .models import CustomUser, StudentProfile



class SignUpForm(UserCreationForm):
    reg_no = forms.CharField(required=True, label="Registration Number")
    department = forms.ChoiceField(choices=StudentProfile.DEPARTMENT_CHOICES, required=True)
    level = forms.ChoiceField(choices=StudentProfile.LEVEL_CHOICES, required=True)

    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = "student"  # ensure role is student
        if commit:
            user.save()
            # Create StudentProfile only if it does not already exist
            StudentProfile.objects.get_or_create(
                user=user,
                defaults={
                    "reg_no": self.cleaned_data["reg_no"],
                    "department": self.cleaned_data["department"],
                    "level": self.cleaned_data["level"],
                },
            )
        return user



class EmailLoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={"placeholder": "Enter your email", "class": "form-input"})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"placeholder": "Enter your password", "class": "form-input"})
    )

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if email and password:
            user = authenticate(email=email, password=password)
            if user is None:
                raise forms.ValidationError("Invalid email or password")
            self.user = user  # store user for view
        return cleaned_data

    def get_user(self):
        return getattr(self, "user", None)

