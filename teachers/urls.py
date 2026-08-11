from django.urls import path

from .views import TeacherListCreateView, TeacherListDeleteView


urlpatterns = [
    path("", TeacherListCreateView.as_view(), name="teacher-list"),
    path("<int:pk>/", TeacherListDeleteView.as_view(), name="teacher-detail"),
]