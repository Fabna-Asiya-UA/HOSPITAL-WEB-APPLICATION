from django.urls import path,include
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('home',views.home,name='home'),
    path('base',views.base,name='base'),
    path('about',views.about,name='about'),
    path('booking',views.booking,name='booking'),
    path('contact us',views.contactus,name='contact us'),
    # path('register',views.register,name='register'),
    path('doctors',views.doctors,name='doctors'),
    path('departments',views.departments,name='departments'),



    # path('food/base1',views.base1,name='base1'),
    # path('food/about',views.about,name='about'),
    # path('food/menu',views.menu,name='menu'),
    # path('food/chefs',views.chefs,name='chefs'),
    # path('food/contact',views.contact,name='contact'),
    # path('food/gallery',views.gallery,name='gallery'),
    # path('food/home',views.home,name='home'),
    



]