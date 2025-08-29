from django.urls import path
from . import views

urlpatterns = [
    # Home & Auth
    path('', views.index, name=""),
    path('my-login/', views.my_login, name="my-login"),  # add trailing slash
    path('sign-up/', views.sign_up, name="sign-up"),     # add trailing slash
    path('redirect/', views.role_redirect, name='role_redirect'),
    path('logout', views.my_logout, name="logout"),
   


    # Admin Page
    path('dashboard', views.admin_board, name="dashboard"),

    # Lecturer Page
    path('lec-dashboard', views.lecturer_board, name="lec-dashboard"),

    # Student Page
    path('std-board', views.student_board, name="std-board"),
]
