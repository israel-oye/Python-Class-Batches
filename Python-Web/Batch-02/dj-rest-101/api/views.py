from django.core.exceptions import ValidationError
from django.shortcuts import render
from rest_framework import permissions, status
from rest_framework.decorators import api_view
from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    ListCreateAPIView,
    RetrieveAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from .models import Course, Student, Teacher
from .serializers import (
    CourseSerializer,
    StudentCreateSerializer,
    StudentSerializer,
    TeacherSerializer,
)


class CoursesView(ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class StudentListCreateView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentCreateView(CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentRUDView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# Create your views here.
class StudentView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentCreateSerializer(data=request.data)
        

        if serializer.is_valid():
            new_student = serializer.save()
            ser = StudentSerializer(instance=new_student)
            print(ser.data)
            return Response(data=ser.data, status=status.HTTP_201_CREATED)
        
        return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailView(APIView):
    def get_student(self, pk):
        try:
            student = Student.objects.filter(id=pk).first()
        except ValidationError:
            student = None
        return student
    
    def get(self, request, pk):
        student = self.get_student(pk)

        if student is None:
            return Response(
                data={'message': "Student not found"}, 
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializer(student)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def put(self, request, pk):
        student = self.get_student(pk)
        
        if student is None:
            return Response(
                data={'message': "Student not found"}, 
                status=status.HTTP_404_NOT_FOUND
        )

        print(student.__dict__)
        ser = StudentSerializer(student, data=request.data)
        if ser.is_valid():
            student = ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        student = self.get_student(pk)
        
        if student is None:
            return Response(
                data={'message': "Student not found"}, 
                status=status.HTTP_404_NOT_FOUND
        )

        ser = StudentSerializer(student, data=request.data, partial=True)
        if ser.is_valid():
            student = ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        student = self.get_student(pk)
        
        if student is None:
            return Response(
                data={'message': "Student not found"}, 
                status=status.HTTP_404_NOT_FOUND
        )

        student.delete()
        return Response(
            data={"message": "Deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
