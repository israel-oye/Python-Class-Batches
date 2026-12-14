from django.contrib import admin

from api.models import Course, Student, Teacher

# Register your models here.
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Course)
