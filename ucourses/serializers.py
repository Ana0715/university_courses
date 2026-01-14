from rest_framework import serializers
from .models import University, Course, UniversityCourse

class UniversityCourseSerializer(serializers.ModelSerializer):
    university_name = serializers.CharField(source='university.name', read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)  

    class Meta:
        model = UniversityCourse
        read_only_fields = ['id']
        fields = [
            'id',
            'university_name',
            'course_title',
            'semester',
            'duration_weeks'
        ]

class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        read_only_fields = ['id']
        fields = ['id', 'name', 'country',]


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        read_only_fields = ['id']
        fields = ['id', 'title', 'description']



