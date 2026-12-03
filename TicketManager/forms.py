from .models import Ticket
from django import forms

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['ID', 'Version', 'StudentID', 'Status', 'Category', 'Content', 'Time', 'ResolvingStaffID']