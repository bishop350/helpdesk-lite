from django import forms
from django.contrib.auth.models import User
from .models import Ticket


# CUSTOMER TICKET CREATION FORM
class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = [
            'title',
            'description',
            'category',
            'priority',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter your problem title'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the problem you are experiencing',
                'rows': 5
            }),
        }


# TECHNICIAN ASSIGNMENT FORM
class AssignTicketForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['assigned_to']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        technicians_group = User.objects.filter(
            groups__name='Technicians'
        )

        self.fields['assigned_to'].queryset = technicians_group.distinct()
        self.fields['assigned_to'].empty_label = 'Select a technician'


# UPDATE TICKET STATUS FORM
class UpdateTicketStatusForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = ['status']

        widgets = {
            'status': forms.Select()
        }