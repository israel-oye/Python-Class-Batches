import uuid

from django.core.validators import RegexValidator
from django.db import models


# Create your models here.
class GradeChoices(models.TextChoices):
    LEVEL_1 = '100 Level'
    LEVEL_2 = "200 Level"
    LEVEL_3 = "300 Level"
    LEVEL_4 = "400 Level"
    LEVEL_5 = "500 Level"

class Student(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    first_name = models.CharField(max_length=50, null=False)
    last_name = models.CharField(max_length=50, null=False)
    age = models.IntegerField()
    grade = models.CharField(max_length=9, choices=GradeChoices.choices)
    date_joined = models.DateTimeField(auto_now_add=True)
    teacher_id = models.ForeignKey(
        "Teacher", 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='students'
    )

    def __str__(self):
        return f"<Student {self.first_name} | {self.grade}>"
    

class Teacher(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    first_name = models.CharField(max_length=50, null=False)
    last_name = models.CharField(max_length=50, null=False)
    years_of_experience = models.IntegerField(default=1)
    date_of_employment = models.DateField()

    def __str__(self):
        return f"<Teacher {self.first_name}>"


class Course(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=20, unique=True, blank=False)
    course_code = models.CharField(
        max_length=7, 
        validators=[RegexValidator(r"[A-Z]{3} \d{3}")]
    )
    instructor = models.OneToOneField(
        'Teacher', 
        on_delete=models.SET_NULL, 
        related_name='courses', 
        null=True
    )
    students = models.ManyToManyField(Student, related_name='courses')

    def __str__(self):
        return f"<Course {self.course_code}>"
