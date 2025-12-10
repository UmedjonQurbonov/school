from rest_framework import serializers
from .models import Teacher, Course, Student, Enrollment
from datetime import datetime


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['id', 'name', 'email']

    def validate_email(self, value):
        if '@' not in value:
            raise serializers.ValidationError("Email should have '@'")
        return value


class CourseSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.PrimaryKeyRelatedField( queryset=Teacher.objects.all(), source='teacher', write_only=True) 

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'teacher', 'teacher_id']


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'birth_year']

    def validate_birth_year(self, value):
        current_year = datetime.now().year
        if value > current_year:
            raise serializers.ValidationError(f"Year of birth cant be bigger then {current_year}")
        return value

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['name'] = data['name'].capitalize()
        return data


class EnrollmentSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField( queryset=Student.objects.all(), source='student', write_only=True)
    course_id = serializers.PrimaryKeyRelatedField( queryset=Course.objects.all(), source='course', write_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'student_id', 'course_id','date']


    def validate(self, data):
        student = data.get('student')
        course = data.get('course')
        
        if self.instance:       
            if Enrollment.objects.filter( student=student, course=course).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("This student already study in another course")
        else:
            if Enrollment.objects.filter(student=student, course=course).exists():
                raise serializers.ValidationError("This student already study in this course")
        
        return data