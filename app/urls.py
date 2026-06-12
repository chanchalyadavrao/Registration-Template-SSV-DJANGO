from django.contrib import admin
from django.urls import path,include
from . import views
urlpatterns = [
    path("",views.registration, name="registration"),
    path("userregister/",views.userregister, name="userregister"),
    path("loginpage/",views.loginpage,name="loginpage"),
    path("loginuser/",views.loginuser,name="login")
    
   
]