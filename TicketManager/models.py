
from django.db import models
from django.conf import settings

class Ticket(models.Model):
    ID = models.IntegerField(primary_key=True)
    StudentID = models.ForeignKey('Student', on_delete=models.CASCADE)
    Status = models.CharField(max_length=20)
    Category = models.CharField(max_length=50)
    Content = models.TextField(max_length=500)
    StaffResponse = models.TextField(blank=True, null=True, max_length=500)
    Time = models.DateTimeField(auto_now_add=True)
    ResolvingStaffID = models.ForeignKey(
        'Staff',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

class Student(models.Model):
    StudentID = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

class Staff(models.Model):
    StaffID = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )