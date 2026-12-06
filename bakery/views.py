from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

def home(request):
     return render(request, 'bakery/home.html', {'error': ''})
@csrf_exempt
def signup_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        User.objects.create_user(username=u, password=p)
        return redirect('/login/')
    return HttpResponse("<h2>Signup</h2><form method='post'>Username: <input name='username'><br>Password: <input type='password' name='password'><br><button>Signup</button></form>")

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request,username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
         return render(request,'bakery/login.html',{'error':'wrong username or password'})
        return render(requst,'bakery/login.html')
def logout_view(request):
    logout(request)
    return redirect('/')



#to store the loged users
def all_users(request):
    users = User.objects.all()
    text = "<h2>All Registered Users</h2>"
    for u in users:
        text += f"{u.username} <br>"
    text += "<br><a href='/'>Back to Home</a>"
    return HttpResponse(text)


def login_view(request):
    error = ""
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('/')
        error = "Wrong username or password!"
    return render(request, 'bakery/login.html', {'error': error})