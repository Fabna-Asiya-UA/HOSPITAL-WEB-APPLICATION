from django.contrib import admin
from .models import Departments,Doctors,Booking
admin.site.register(Departments)
admin.site.register(Doctors)
class BookingAdmin(admin.ModelAdmin):
    list_display=('id','book_name','book_phone','book_email','dr_name','book_date','booked_on')
admin.site.register(Booking,BookingAdmin)
# Register your models here.
