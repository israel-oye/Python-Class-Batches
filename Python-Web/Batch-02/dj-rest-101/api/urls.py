from django.urls import path

from api.views import StudentView

urlpatterns = [
    path('students', StudentView.as_view()),
]