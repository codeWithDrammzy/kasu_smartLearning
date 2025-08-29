from django.shortcuts import render, redirect
from . forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import EmailLoginForm
from django.contrib.auth import login, logout



########## Home Page views #############

def index (request):
    return render ( request, 'e_learning/homePage/index.html')



def my_login(request):
    form = EmailLoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)

        # role-based redirect using URL names
        if user.is_admin:
            return redirect("dashboard")       # use URL name only
        elif user.is_lecturer:
            return redirect("lec-dashboard")   # use URL name only
        elif user.is_student:
            return redirect("std-board")       # use URL name only

    return render(request, 'e_learning/homePage/my-login.html', {"form": form})


def my_logout(request):
    logout(request) 
    return redirect("my-login") 



def sign_up (request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("my-login")  # later setup login
    else:
        form = SignUpForm()
    context = {'form':form}
    return render ( request, 'e_learning/homePage/sign-up.html', context)



def role_redirect(request):
    user = request.user
    if user.role == "admin":
        return redirect("admin:index")
    elif user.role == "lecturer":
        return redirect("/lecturer/dashboard/")
    elif user.role == "student":
        return redirect("/student/dashboard/")
    else:
        return redirect("/")



########## Admin Page Views ############
def admin_board(request):
    return render(request, 'e_learning/adminPage/dashboard.html')


########## Lecturer Page Views ############
def lecturer_board(request):
    return render(request, 'e_learning/lecturerPage/lec-dashboard.html')


########## Students Page Views ############
def student_board(request):
    return render(request, 'e_learning/studentPage/std-board.html')