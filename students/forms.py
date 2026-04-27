from django import forms
from .models import ExamSubmission

class ExamSubmissionForm(forms.ModelForm):
    class Meta:
        model = ExamSubmission
        fields = ['full_name', 'course', 'year', 'address', 'phone_number']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your full name'}),
            'course': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your course'}),
            'year': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your year'}),
            'address': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Enter your address', 'rows': 3}),
            'phone_number': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your phone number'}),
        }
