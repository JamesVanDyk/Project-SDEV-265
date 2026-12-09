from django.db import models
from django.conf import settings

class Ticket(models.Model):
    ID = models.IntegerField(primary_key=True)
    StudentID = models.ForeignKey('Student', on_delete=models.CASCADE)
    Status = models.CharField(max_length=10)
    Category = models.CharField(max_length=50)
    Content = models.TextField()
    Time = models.DateTimeField(auto_now_add=True)
    ResolvingStaffID = models.ForeignKey('Staff', on_delete=models.SET_NULL, null=True, blank=True)

class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    StudentID = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)
    
class Staff(models.Model):
    StaffID = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)