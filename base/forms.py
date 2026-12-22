from django import forms
from django.utils import timezone
from .models import ReservationModel


class MessageForm(forms.Form):
    subject = forms.CharField(max_length=50, strip=True)
    message = forms.CharField(max_length=400, strip=True)


class ReservationForm(forms.ModelForm):
    class Meta:
        model = ReservationModel
        fields = ('date_time', 'name', 'email', 'guest', 'phone')
        widgets = {'date_time': forms.DateTimeInput(attrs={'type': 'datetime-local'})}

    def clean_date_time(self):
        date_time = self.cleaned_data['date_time']
        if date_time <= timezone.now():
            raise forms.ValidationError('Choose a date and time in the future.')
        return date_time
