from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
    path('create/', views.add_student, name='add_student'),
    path('update/<int:pk>/', views.update_student, name='update_student'),
]