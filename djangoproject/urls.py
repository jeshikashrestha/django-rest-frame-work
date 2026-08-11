from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("appu.urls")),
    path("api/teachers/", include("teachers.urls")),
]