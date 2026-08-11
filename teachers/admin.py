from django.contrib import admin
from .models import Subject, Teachers


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Subject._meta.fields]


@admin.register(Teachers)
class TeacherAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Teachers._meta.fields]