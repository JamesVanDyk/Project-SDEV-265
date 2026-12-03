from django.db import models

class Ticket(models.Model):
    pk = models.CompositePrimaryKey("ID", "Version")
    ID = models.IntegerField()
    Version = models.IntegerField
    StudentID = models.ForeignKey('Student', on_delete=models.CASCADE)
    Status = models.CharField(max_length=10)
    Category = models.CharField(max_length=50)
    Content = models.TextField()
    Time = models.DateTimeField(auto_now_add=True)
    ResolvingStaffID = models.ForeignKey('Staff', on_delete=models.SET_NULL, null=True, blank=True)

class Student(models.Model):
    StudentID = models.CharField(max_length=20, primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)

class Staff(models.Model):
    StaffID = models.CharField(max_length=20, primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Password = models.CharField(max_length=100)