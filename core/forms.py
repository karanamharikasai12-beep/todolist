from django import forms

from tasks.models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date", "priority"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "What needs to get done?"}),
            "description": forms.Textarea(
                attrs={"placeholder": "Add a note (optional)", "rows": 3}
            ),
            "due_date": forms.DateInput(attrs={"type": "date"}),
            "priority": forms.Select(),
        }
