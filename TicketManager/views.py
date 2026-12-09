
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.utils import timezone

from .models import Student, Ticket
from .forms import TicketForm


# Check whether the user belongs to the Students group
def is_student(user):
    return user.groups.filter(name='Students').exists()


# Check whether the user belongs to the IT Staff group
def is_it_staff(user):
    return user.groups.filter(name='IT Staff').exists()


# Restrict access to student pages
student_required = user_passes_test(
    is_student,
    login_url='loginpage'
)


# Restrict access to IT staff pages
staff_required = user_passes_test(
    is_it_staff,
    login_url='loginpage'
)


# Student page
@student_required
def studentpage(request):
    return render(request, 'studentpage.html')


# Login page (email and password)
def loginpage(request):
    if request.method == 'POST':
        email = request.POST.get('username', '').strip()
        password = request.POST.get('password')

        User = get_user_model()

        try:
            account = User.objects.get(email__iexact=email)

            user = authenticate(
                request,
                username=account.username,
                password=password
            )

        except User.DoesNotExist:
            user = None

        except User.MultipleObjectsReturned:
            user = None

        if user is not None:
            if user.groups.filter(name='Students').exists():
                login(request, user)
                return redirect('studentpage')

            elif user.groups.filter(name='IT Staff').exists():
                login(request, user)
                return redirect('ticketboard')

            else:
                messages.error(
                    request,
                    'Your account has no assigned role.'
                )

        else:
            messages.error(
                request,
                'Invalid email address or password.'
            )

    return render(request, 'login.html')


# Student ticket submission
@student_required
def submitticket(request):

    student = get_object_or_404(
        Student,
        user=request.user
    )

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.StudentID = student
            ticket.Status = 'Open'
            ticket.Time = timezone.now()
            ticket.ResolvingStaffID = None
            ticket.save()

            messages.success(
                request,
                'Your ticket has been submitted successfully.'
            )

            return redirect('submitticket')

    else:
        form = TicketForm()

    return render(
        request,
        'submitticket.html',
        {'form': form}
    )


# IT staff dashboard
@staff_required
def ticketboard(request):

    tickets = Ticket.objects.all().order_by('-Time')

    open_tickets = Ticket.objects.filter(
        Status='Open'
    ).count()

    in_progress_tickets = Ticket.objects.filter(
        Status='In Progress'
    ).count()

    resolved_tickets = Ticket.objects.filter(
        Status='Resolved'
    ).count()

    context = {
        'tickets': tickets,
        'open_tickets': open_tickets,
        'in_progress_tickets': in_progress_tickets,
        'resolved_tickets': resolved_tickets,
    }

    return render(
        request,
        'ticketboard.html',
        context
    )


# IT staff ticket details and status updates
@staff_required
def ticket_detail(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        ID=ticket_id
    )

    if request.method == 'POST':
        new_status = request.POST.get('status')

        if new_status in ['Open', 'In Progress', 'Resolved']:
            ticket.Status = new_status
            ticket.save()

            messages.success(
                request,
                'Ticket status updated successfully.'
            )

    return render(
        request,
        'ticketdetail.html',
        {'ticket': ticket}
    )


# Home page
def home(request):
    return render(request, 'home.html')

# Log out the current user
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have logged out successfully.')
        return redirect('loginpage')

    return redirect('home')