from django import forms
from .models import JobApplication


class DateInput(forms.DateInput):
    input_type = "date"


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = [
            "company", "role", "status", "job_type",
            "location", "salary", "link",
            "date_applied", "deadline", "notes",
        ]
        widgets = {
            "date_applied": DateInput(),
            "deadline": DateInput(),
            "notes": forms.Textarea(attrs={"rows": 4}),
            "company": forms.TextInput(attrs={"placeholder": "e.g. Google"}),
            "role": forms.TextInput(attrs={"placeholder": "e.g. Backend Engineer Intern"}),
            "location": forms.TextInput(attrs={"placeholder": "e.g. Bengaluru / Remote"}),
            "salary": forms.TextInput(attrs={"placeholder": "e.g. ₹8-12 LPA"}),
            "link": forms.URLInput(attrs={"placeholder": "https://..."}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (css + " field-input").strip()
