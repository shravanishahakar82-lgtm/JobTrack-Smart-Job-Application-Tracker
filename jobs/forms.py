from django import forms
from .models import Job


class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'company_name',
            'job_role',
            'location',
            'job_type',
            'salary',
            'status',
            'applied_date',
            'interview_date',
            'job_link',
            'notes',
        ]

        widgets = {
            'company_name': forms.TextInput(attrs={
                'placeholder': 'Enter company name'
            }),
            'job_role': forms.TextInput(attrs={
                'placeholder': 'Enter job role'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter job location'
            }),
            'job_type': forms.Select(),
            'salary': forms.TextInput(attrs={
                'placeholder': 'e.g. 3-4 LPA'
            }),
            'status': forms.Select(),
            'applied_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'interview_date': forms.DateInput(attrs={
                'type': 'date'
            }),
            'job_link': forms.URLInput(attrs={
                'placeholder': 'https://company.com/careers'
            }),
            'notes': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Add interview details, follow-up notes, etc.'
            }),
        }

    def clean_company_name(self):
        company_name = self.cleaned_data.get('company_name')

        if not company_name or not company_name.strip():
            raise forms.ValidationError("Company name is required.")

        return company_name.strip()

    def clean_job_role(self):
        job_role = self.cleaned_data.get('job_role')

        if not job_role or not job_role.strip():
            raise forms.ValidationError("Job role is required.")

        return job_role.strip()

    def clean_location(self):
        location = self.cleaned_data.get('location')

        if not location or not location.strip():
            raise forms.ValidationError("Location is required.")
    

        return location.strip()