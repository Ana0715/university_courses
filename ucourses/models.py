from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=600)

    def __str__(self):
        return self.title

class UniversityCourse(models.Model):
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='university_courses')
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    semester = models.CharField(max_length=100)
    duration_weeks = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['university', 'course'], name='unique university and course'),
            models.UniqueConstraint(fields=['course', 'semester'], name='unique course and semester')
        ]

    def __str__(self):
        return f'{self.university.name}: {self.course.title}'
    

