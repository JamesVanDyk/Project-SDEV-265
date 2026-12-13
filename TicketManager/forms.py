from .models import Ticket
from django import forms


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['Category', 'Content']

        widgets = {
            'Category': forms.Select(choices=[
                ('', 'Select an issue category'),
                ('Login Issues', 'Login Issues'),
                ('Password Reset', 'Password Reset'),
                ('Network Issues', 'Network Issues'),
                ('Software Issues', 'Software Issues'),
                ('Hardware Issues', 'Hardware Issues'),
                ('Canvas Issues', 'Canvas Issues'),
                ('Email Issues', 'Email Issues'),
                ('Other', 'Other'),
            ]),

            'Content': forms.Textarea(attrs={
                'rows': 6,
                'placeholder': 'Please describe your technical issue in detail.'
            }),
        }