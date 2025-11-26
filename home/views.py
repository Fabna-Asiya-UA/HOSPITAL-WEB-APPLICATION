from django.shortcuts import render
from django.http import HttpResponse
from .models import Departments,Doctors,Booking
from .form import BookingForm

# Create your views here.
def index(request):
    # fruits=['mango','banana','apple','cherry']
    # context = {'fruits':fruits}
    # return render(request,'index.html',context)
    number=[1,2,3,4,5,6,7,8,9]
    context = {'number':number}
    return render(request,'index.html',context)
#     numbers={
#         'num1':0
#     }
    # return render(request,'index.html',context=numbers)
    # person={
    #     'name':'john',
    #     'age':20,
    #     'place':'calicut'
    # }
    # return render(request, 'index.html', context=person)



def home(request):
    return render(request,'home.html')
def base(request):
    return render(request,'base.html')
def about(request):
    return render(request,'about.html')
def booking(request):
    if request.method =="POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            form.save()
            return render(request,'confirmation.html')
    else:
             form=BookingForm()


    dict_form={
        'form':form
    }
    
    return render(request,'booking.html',dict_form )
def contactus(request):
    return render(request,'contact us.html')
# def register(request):
#     return render(request,'register.html')
def doctors(request):
    dict_doctors ={
        'doctors' :Doctors.objects.all()
    }
    return render(request,'doctors.html',dict_doctors)
def departments(request):
    dict_dept ={
        'dept' :Departments.objects.all()
    }
    return render(request,'departments.html',dict_dept)




# def home(request):
#     return render(request,'food/home.html')
# def base1(request):
#     return render(request,'food/base1.html')
# def chefs(request):
#     return render(request,'food/chefs.html')
# def contact(request):
#     return render(request,'food/contact.html')
# def gallery(request):
#     return render(request,'food/gallery.html')
# def menu(request):
#     return render(request,'food/menu.html')
# def about(request):
#     return render(request,'food/about.html')





