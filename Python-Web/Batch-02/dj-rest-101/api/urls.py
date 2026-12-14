from django.urls import path

from api.views import (
    CoursesView,
    StudentDetailView,
    StudentListCreateView,
    StudentView,
    TeacherViewSet,
)

teacher_list = TeacherViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

# Map detail endpoints (GET single, PUT/PATCH update, DELETE destroy)
teacher_detail = TeacherViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})


urlpatterns = [
    path("students", StudentView.as_view()),
    path("all-students", StudentListCreateView.as_view()),
    path("students/<pk>", StudentDetailView.as_view()),
    path("teachers", teacher_list),
    path("teachers/<uuid:pk>", teacher_detail),
    path('courses', CoursesView.as_view()),
]
