from django import forms

from activity.models import Activity


class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = '__all__'
        widgets = {
            'closing_date': forms.DateTimeInput(attrs={
                'type': 'datetime-local'
            }
            )
        }
