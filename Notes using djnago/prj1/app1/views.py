from django.shortcuts import render,redirect,get_object_or_404
from .models import Note
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def home(request):
    return render(request,'home.html')

@login_required
def add(request):
    if request.method =="POST":
        title = request.POST.get('name')
        content = request.POST.get('content')

        Note.objects.create(
            title=title,
            content=content,
            user=request.user
        )
        return redirect('home')
    return render(request, 'add.html')

@login_required
def update(request,id):
    notes = get_object_or_404(Note, id=id, user=request.user)
    if request.method=="POST":
        notes.title=request.POST.get('title')
        notes.content=request.POST.get('content')
        notes.save()
        return redirect('read')
    return render(request,'update.html',{notes:'notes'})

@login_required
def delete(request,id):
    data = get_object_or_404(Note, id=id, user=request.user)
    data.delete()
    return redirect('read')

@login_required
def read(request):
    read = Note.objects.filter(user=request.user)
    return render(request, 'read.html', {'read': read})


def user_register(request):
    if request.method=='POST':
        firstname=request.POST.get('firstname')
        lastname=request.POST.get('lastname')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request,'Username is already exists')
            return redirect(request,'user_register.html')
        user=User.objects.create_user(username=username,password=password,first_name=firstname,last_name=lastname)
        return redirect('user_login')
    return render(request,'user_register.html')


def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if not User.objects.filter(username=username).exists():
            messages.error(request,'Username does not exists')
            return redirect('user_login')
        user=authenticate(username=username,password=password)
        if user is None:
            messages.error(request,'Invalied password')
            return redirect('user_login')
        else:
            login(request,user)
            return redirect('home')
    return render(request,'user_login.html')


def user_logout(request):
    logout(request)
    return redirect(user_login)
