#from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Student, Ticket
from .forms import TicketForm

from django.views.decorators.http import require_POST
@login_required(login_url='loginpage')
def studentpage(request):
    student = get_object_or_404(Student, user=request.user)

    tickets = Ticket.objects.filter(
        StudentID=student
    ).order_by('-Time')

    context = {
        'tickets': tickets,
        'open_count': tickets.filter(Status='Open').count(),
        'in_progress_count': tickets.filter(Status='In Progress').count(),
        'resolved_count': tickets.filter(Status='Resolved').count(),
    }

    return render(request, 'studentpage.html', context)
def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # User is authenticated, log them in
            login(request, user)
            return redirect('studentpage')  # Redirect to the student page after successful login
        else:
            # Invalid credentials, show an error message
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')

@require_POST
def logoutpage(request):
    logout(request)
    return redirect('loginpage')


@login_required(login_url='loginpage')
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