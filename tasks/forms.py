from django import forms
from django.utils import timezone

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Finish Math assignment'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Optional details...'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if not title:
            raise forms.ValidationError('Task title cannot be empty.')
        return title

    def clean_due_date(self):
        due_date = self.cleaned_data.get('due_date')
        # Only enforce "no past date" for brand new tasks, so editing an
        # existing (already past-due) task doesn't break.
        if due_date and not self.instance.pk and due_date < timezone.localdate():
            raise forms.ValidationError('Due date cannot be in the past.')
        return due_date
