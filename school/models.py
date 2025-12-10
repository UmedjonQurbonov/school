from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey( Teacher, on_delete=models.CASCADE, related_name='courses',)

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=100)
    birth_year = models.IntegerField()

    def __str__(self):
        return self.name

    def clean(self):
        current_year = datetime.now().year
        if self.birth_year > current_year:
            raise ValidationError({'birth_year': f'year of birth cant be bigger then {current_year}'})


class Enrollment(models.Model):
    student = models.ForeignKey( Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey( Course, on_delete=models.CASCADE, related_name='enrollments')
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name}: {self.course.title}"