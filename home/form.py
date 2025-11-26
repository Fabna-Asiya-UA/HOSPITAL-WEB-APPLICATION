from django import forms
from .models import Booking

class DateInput(forms.DateInput):
    input_type='date'

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'

        widgets={
            'book_date' :DateInput()


        }

        labels ={
            'book_name' :'Patient name',
            'book_phone' :'Patient Phone',
            'book_email' :'Patient Email',
            'dr_name' :'Doctor Name',
            'book_date' :'Booking Date',
        }
