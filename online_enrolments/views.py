from django.shortcuts import render, redirect
from django.http import HttpResponse 
from django.views import View
from .models import Profilesss, Schools, Achivements, Department, Consideration
from .forms import StudentForm, StudentForm1
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from django.contrib.auth import authenticate, login, logout

from .forms import RegistrationForm



def register_user(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Account Created, you can now login')
            return redirect('login_user')
        else:
            messages.error(request, "Mali")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome kana ulit{username}!")
                return redirect('dashboard')
            else:
                messages.error(request, "invalid user/pass")
        else:
            messages.error(request, "Mali ka")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form':form})

def logout_user(request):
    logout(request)
    messages.info(request, 'You have been logged out')
    return redirect('login_user')

def dashboard(request):
    return render(request, 'accounts/dashboard.html')




def studentback(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'Success.html')
    else:
        form = StudentForm()
    return render(request, 'home.html',{'form':form})


def studentback1(request):
    if request.method == 'POST':
        form = StudentForm1(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'Success.html')
    else:
        form = StudentForm()
    return render(request, 'home1.html',{'form':form})




def edit_profile(request):  # Only their own profile

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=Profilesss)
        if form.is_valid():
            form.save()
            return redirect('profile_view')  # Redirect after saving
    else:
        form = StudentForm(instance=Profilesss)

    return render(request, 'edit_profile.html', {'form': form})



def Profile(request):
    proo = Profilesss.objects.all()
    return render(request, "Profile.html",{"proo": proo})

def Dept(request):
    DEPTs = Department.objects.all()
    return render(request, "Dept.html",{"DEPTs": DEPTs})

def Cons(request):
    conn = Consideration.objects.all()
    return render(request, "consideration.html",{"conn": conn})

def Schoo(request):
    school = Schools.objects.all()
    return render(request, "School.html",{"school": school})

def ach(request):
    Achive = Achivements.objects.all()
    return render(request, "Achivements.html",{"Achive": Achive})