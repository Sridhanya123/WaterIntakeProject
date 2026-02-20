from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from .models import WaterIntake
from datetime import date
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import models

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('add')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def add_water(request):
    if request.method == 'POST':
        quantity = request.POST['quantity']

        exists = WaterIntake.objects.filter(
            user=request.user,
            date=date.today()
        ).exists()

        if exists:
            return render(request, 'add.html', {'error': 'Already added today!'})

        WaterIntake.objects.create(
            user=request.user,
            quantity=quantity
        )
        return redirect('list')

    return render(request, 'add.html')


@login_required
def list_water(request):
    data = WaterIntake.objects.filter(user=request.user).order_by('-date')

    paginator = Paginator(data, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'list.html', {'page_obj': page_obj})


@login_required
def edit_water(request, id):
    data = WaterIntake.objects.get(id=id)

    if request.method == 'POST':
        data.quantity = request.POST['quantity']
        data.save()
        return redirect('list')

    return render(request, 'edit.html', {'data': data})


@login_required
def delete_water(request, id):
    data = WaterIntake.objects.get(id=id)
    data.delete()
    return redirect('list')


@login_required
def difference(request):
    result = None

    if request.method == 'POST':
        d1 = request.POST['date1']
        d2 = request.POST['date2']

        total1 = WaterIntake.objects.filter(user=request.user, date=d1).aggregate(models.Sum('quantity'))['quantity__sum'] or 0
        total2 = WaterIntake.objects.filter(user=request.user, date=d2).aggregate(models.Sum('quantity'))['quantity__sum'] or 0

        result = abs(total1 - total2)

    return render(request, 'difference.html', {'result': result})