from django.db import models
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import University, Course, UniversityCourse
from .serializers import UniversitySerializer, CourseSerializer, UniversityCourseSerializer

class UniversityViewSet(ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'country']

    @action(detail=True, methods=['get'], url_path='courses', url_name='courses')
    def courses(self, request, pk=None):
        """Эндпоинт: /universities/{id}/courses/"""
        university = self.get_object()
        university_courses = UniversityCourse.objects.filter(university=university)
        serializer = UniversityCourseSerializer(university_courses, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'], url_path='course-stats', url_name='course-stats')
    def course_stats(self, request, pk=None):
        """Эндпоинт: /universities/{id}/course-stats/"""
        university = self.get_object()
        university_courses = UniversityCourse.objects.filter(university=university)

        total_courses = university_courses.count()
        avg_duration = university_courses.aggregate(avg=models.Avg('duration_weeks'))['avg'] or 0

        data = {
            'total_courses': total_courses,
            'average_duration': round(avg_duration, 1)
        }
        return Response(data)


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [SearchFilter]
    search_fields = ['title']


class UniversityCourseViewSet(ModelViewSet):
    queryset = UniversityCourse.objects.select_related('university', 'course').all()
    serializer_class = UniversityCourseSerializer
    http_method_names = ['get', 'post', 'patch', 'delete']
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    filterset_fields = {
        'semester': ['exact', 'contains'],
        'duration_weeks': ['gte', 'lte']
    }
    search_fields = ['university__name', 'course__title']
    ordering_fields = ['duration_weeks', 'semester']
