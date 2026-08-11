from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100)
    duration = models.IntegerField()

    def __str__(self):
        return self.name


class Teachers(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="teachers"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name