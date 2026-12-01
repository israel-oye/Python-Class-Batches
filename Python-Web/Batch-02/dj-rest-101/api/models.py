import uuid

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
    

