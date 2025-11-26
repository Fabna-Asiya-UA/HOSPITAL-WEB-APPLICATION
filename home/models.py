from django.db import models

# Create your models here.
class Departments(models.Model):
    dep_name =models.CharField(max_length=100)
    dep_descriptions =models.TextField()
    def __str__(self):
        return self.dep_name

class Doctors(models.Model):
    dr_name =models.CharField(max_length=100)
    dr_specification =models.CharField()
    dr_image =models. ImageField(upload_to='doctors')
    dep_name =models.ForeignKey(Departments,on_delete=models.CASCADE)
    def __str__(self):
        return self.dr_name +'-('+self.dr_specification+')'
    
class Booking(models.Model):
    book_name=models.CharField(max_length=100)
    book_phone =models.CharField(max_length=15)
    book_email =models. EmailField()
    dr_name =models.ForeignKey(Doctors,on_delete=models.CASCADE)
    book_date =models.DateField()
    booked_on=models.DateField(auto_now=True)
    def __str__(self):
        return self.book_name 




    