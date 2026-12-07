from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def login_view(request):
    error = None
    if request.method == 'POST':
        uname = request.POST.get('username', '')
        pwd = request.POST.get('password', '')
        user = authenticate(request, username=uname, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        error = 'Invalid username or password.'
    return render(request, 'login.html', {'error': error})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')