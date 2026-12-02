from django.http import HttpResponse
from django.shortcuts import render

def studentpage(request):
    return HttpResponse("Hello, this is the student page.")

def ticketboard(request):
    return HttpResponse("Welcome to the IT Board page.")
def home(request):
    return render(request, 'home.html')