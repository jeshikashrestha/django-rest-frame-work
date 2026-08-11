from django.db import models

# Create your models here.


class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.IntegerField()

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="students"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name