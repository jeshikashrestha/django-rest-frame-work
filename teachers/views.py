from rest_framework import generics, mixins

from .models import Teachers
from .serializers import TeacherSerializer


class TeacherListDeleteView(
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView,
):
    queryset = Teachers.objects.all()
    serializer_class = TeacherSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)


class TeacherListCreateView(generics.ListCreateAPIView):
    queryset = Teachers.objects.all()
    serializer_class = TeacherSerializer