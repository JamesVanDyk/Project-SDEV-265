from django.http import HttpResponse

def studentpage(request):
    return HttpResponse("Hello, this is the student page.")

def ticketboard(request):
    return HttpResponse("Welcome to the IT Board page.")