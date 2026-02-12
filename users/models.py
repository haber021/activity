from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    full_name = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    emial = models.CharField(max_length=100)
    address = models.CharField(max_length=20)
    phone_no = models.CharField(max_length=20)

    # OOP method
    def get_info(self):
        return f"{self.name}, {self.age} years old, enrolled in {self.course}"

    def __str__(self):
        return self.name