from django.shortcuts import render
from .models import user 

def registration(request):
    return render(request, 'app/registeration tamplate.html')


def userregister(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        existing_user = user.objects.filter(Email=email).exists()

        if existing_user:
            message = "user already exist"
            return render(request, 'app/registeration tamplate.html', {'msg': message})

        if password == cpassword:
            message = "welcome"
            newuser=user.objects.create(
                Username=username,
                Email=email,
                Password=password
            )
            return render(request, 'app/login.html', {'msg': message})
        else:
            message = "your password and confirm password does not matched"
            return render(request, 'app/registeration tamplate.html', {'msg': message})

    return render(request, 'app/registeration tamplate.html')



def loginpage(request):
    return render(request,'app/login.html')

def loginuser(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        found_user = user.objects.filter(Email=email).first()

        if found_user:

            if found_user.Password == password:

                request.session['Username'] = found_user.Username
                request.session['Email'] = found_user.Email

                message = "Login Successful"

                return render(request,'app/home.html',{'msg': message}
                )

            else:

                message = "Invalid Password"

                return render(
                    request,
                    'app/login.html',
                    {'msg': message}
                )

        else:

            message = "User does not exist"

            return render(
                request,
                'app/registeration tamplate.html',
                {'msg': message}
            )

    return render(request, 'app/login.html')