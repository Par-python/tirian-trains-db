from django.db import IntegrityError, connection
from django.shortcuts import redirect, render


def trip_list(request):
    return render(request, 'core/trip_list.html')


def trip_add(request):
    return render(request, 'core/trip_form.html')
