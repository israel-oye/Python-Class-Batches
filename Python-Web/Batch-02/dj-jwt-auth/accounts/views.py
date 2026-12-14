from django.http import HttpRequest
from rest_framework import permissions, status
from rest_framework.views import APIView, Response

from accounts.models import CustomUser

from .serializers import ProfileSerializer, RegisterSerializer

# Create your views here.

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny,]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request: HttpRequest, pk: int):
        try:
            user = CustomUser.objects.get(id=pk)
        except CustomUser.DoesNotExist:
            return Response(
                {'message': "Invalid user"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.user != user:
            return Response(
                {'message': "Cannot view other user details"},
                status=status.HTTP_403_FORBIDDEN
            )

        ser = ProfileSerializer(instance=user)
        return Response(ser.data, status=status.HTTP_200_OK)