from django.urls import path
from .views import *

urlpatterns = [
    path('teachers/', teacher_list_create, name='teacher-list-create'),
    path('teachers/<int:pk>/', teacher_detail, name='teacher-detail'),
    path('courses/', course_list_create, name='course-list-create'),
    path('courses/<int:pk>/', course_detail, name='course-detail'),
    path('students/', student_list_create, name='student-list-create'),
    path('students/<int:pk>/', student_detail, name='student-detail'),
    path('enrollments/', enrollment_list_create, name='enrollment-list-create'),
    path('enrollments/<int:pk>/', enrollment_detail, name='enrollment-detail'),
]