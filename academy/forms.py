from django import forms
from .models import AdmissionEnquiry, ContactMessage

TERM_CHOICES = [
    ('', '— Select intake term —'),
    ('September 2025', 'September 2025'),
    ('January 2026', 'January 2026'),
    ('September 2026', 'September 2026'),
]

class AdmissionForm(forms.ModelForm):
    start_term = forms.ChoiceField(
        choices=TERM_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    class Meta:
        model = AdmissionEnquiry
        fields = ['parent_name', 'parent_email', 'parent_phone', 'student_name', 'student_age', 'program', 'start_term', 'message']
        widgets = {
            'parent_name':  forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Parent / guardian full name'}),
            'parent_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your@email.com'}),
            'parent_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 (555) 000-0000'}),
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Student's full name"}),
            'student_age':  forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age', 'min': 3, 'max': 19}),
            'program':      forms.Select(attrs={'class': 'form-control'}),
            'message':      forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any additional information or questions...'}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'email':   forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your@email.com'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'What is your enquiry about?'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your message here...'}),
        }
