from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .forms import TicketForm
from django.utils import timezone
from .models import Student

def studentpage(request):
    return HttpResponse("Hello, this is the student page.")

def loginpage(request):
    return render(request, 'login.html')

def submit_ticket(request):
    userID = get_object_or_404(Student, StudentID=request.user.student.StudentID)

    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.StudentID = userID
            ticket.Status = 'Open'
            ticket.Time = timezone.now()
            ticket.resolving_staff_id = None
            ticket.save()
    return HttpResponse("This is the ticket submission page.")

def ticketboard(request):
    return HttpResponse("Welcome to the IT Board page.")