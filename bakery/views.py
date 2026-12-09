from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

def bakery_dashboard(request):
    return render(request, 'bakery/bakery_dashboard.html')

def manager_dashboard(request):
    return render(request, 'bakery/manager_dashboard.html')

def home(request):
     return render(request, 'bakery/home.html', {'error': ''})
@csrf_exempt
def signup_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        r = request.POST.get('role')

        user=User.objects.create_user(username=u, password=p)
        if r == 'manager':
            user.is_staff = True
        else:
            user.is_staff = False
        user.save()
        return redirect('/login/')
    return HttpResponse("<h2>Signup</h2><form method='post'>Username: <input name='username'><br>Password: <input type='password' name='password'><br>Role: <select name='role'><option value='bakery'>Bakery</option><option value='manager'>Manager</option></select><br><button>Signup</button></form>")

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')

        user = authenticate(request,username=u, password=p)
        if user is not None:
            login(request, user)
            role = request.POST.get('selectedRole','manager')
            print("Role received:", role)
            if role =='manager':
                return redirect('/manager_dashboard/')
            elif role == 'bakery':
                return redirect('/bakery_dashboard/')
                return render(request,'bakery/login.html',{'error':'wrong username or password'})
    else:
         return render(request,'bakery/login.html')
   
def logout_view(request):
    logout(request)
    return redirect('/login/')



#to store the loged users
def all_users(request):
    users = User.objects.all()
    text = "<h2>All Registered Users</h2>"
    for u in users:
        text += f"{u.username} <br>"
    text += "<br><a href='/'>Back to Home</a>"
    return HttpResponse(text)


