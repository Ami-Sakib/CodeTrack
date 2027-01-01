
from django import forms
from .models import Class


class ClassForm(forms.ModelForm):

    class Meta:
        model = Class
        fields = [
            'module',
            'title',
            'description',
            'video_url',
        ]

        widgets = {
            'module': forms.Select(attrs={
                'class': 'form-control',
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter class title',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter class description',
                'rows': 5,
            }),
            'video_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter YouTube video URL',
            }),
        }
