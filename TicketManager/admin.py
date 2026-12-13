from django.contrib import admin
from .models import Ticket, Student, Staff

admin.site.register(Ticket)
admin.site.register(Student)
admin.site.register(Staff)