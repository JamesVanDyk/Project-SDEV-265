#from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Student
from .forms import TicketForm

def studentpage(request):
    return render(request, 'studentpage.html')

def submitticket(request):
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
    return render(request, 'submitticket.html', {'form': TicketForm()})

def ticketboard(request):
    return render(request, 'ticketboard.html')

def home(request):
    return render(request, 'home.html')