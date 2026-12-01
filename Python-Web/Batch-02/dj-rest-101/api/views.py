from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Student
from .serializers import StudentCreateSerializer, StudentSerializer


# Create your views here.
class StudentView(APIView):
    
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

@api_view(['GET', 'POST'])
def get_students(req):
    ...