from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    @action(detail=False, methods=["get"])
    def active(self, request):
        students = Student.objects.filter(is_active=True)

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)